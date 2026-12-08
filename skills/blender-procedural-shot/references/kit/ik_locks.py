"""IK locks: hands that stay on grips, feet that stay on pedals or stirrups, a hand on a lever.

The idea: each end bone (hand, foot) gets a lock empty, placed exactly where the bone is in the rest pose and
parented to the thing it must hold (a grip, a pedal, a stirrup, a railing). The limb chain gets an IK
constraint to that empty with a pole for the knee or elbow, and the end bone copies the empty's transform.
When the subject moves, the locks ride along, and the limbs follow with no sliding.

    lock = add_lock(arm, "footL", pedal_obj, coll)                     # empty at the bone, parented to the pedal
    pole = add_pole(coll, knee_world_pos + offset, parent=bike_lean)   # where the knee should point
    ik_chain(arm, "shinL", "footL", lock, pole, chain_count=2)
    fit_pole_angle(arm, "shinL", "shinL")                              # pole angle that keeps the rest pose
    gap_mm = lock_gap_mm(arm, "shinL", lock)                           # measure: tail of the chain vs the lock

Use lock_gap_mm in the check script over every frame. A gap above a few millimetres means the limb cannot
reach (pedal too far, grip too wide) or the pole flips; fix the geometry, never hide it with stretch.
"""
import math
import bpy
from mathutils import Vector


def _parent_keep(child, parent):
    bpy.context.view_layer.update()
    mw = child.matrix_world.copy()
    child.parent = parent
    child.matrix_parent_inverse = parent.matrix_world.inverted()
    child.matrix_world = mw


def add_lock(arm, bone, holder, coll, name=None, size=0.04):
    """An empty at the rest transform of `bone`, parented to `holder` (keeps its world transform)."""
    bpy.context.view_layer.update()
    e = bpy.data.objects.new(name or ("Lock_" + bone), None)
    e.empty_display_size = size
    coll.objects.link(e)
    e.matrix_world = arm.matrix_world @ arm.data.bones[bone].matrix_local
    _parent_keep(e, holder)
    return e


def add_pole(coll, world_pos, parent=None, name="Pole", size=0.05):
    e = bpy.data.objects.new(name, None)
    e.empty_display_size = size
    e.location = Vector(world_pos)
    coll.objects.link(e)
    if parent is not None:
        _parent_keep(e, parent)
    return e


def ik_chain(arm, chain_bone, end_bone, lock, pole=None, chain_count=2, stretch=0.0, copy_end=True):
    pb = arm.pose.bones
    c = pb[chain_bone].constraints.new("IK")
    c.target = lock
    if pole is not None:
        c.pole_target = pole
    c.chain_count = chain_count
    c.use_stretch = stretch > 0
    if stretch > 0:
        b = pb[chain_bone]
        for _ in range(chain_count):
            b.ik_stretch = stretch
            b = b.parent
            if b is None:
                break
    if copy_end:
        ct = pb[end_bone].constraints.new("COPY_TRANSFORMS")
        ct.target = lock
    return c


def fit_pole_angle(arm, chain_bone, mid_bone, coarse_step=2.0, fine_step=0.25):
    """Search the pole angle that puts the middle joint (knee, elbow) back on its rest position.
    Returns (angle_deg, error_mm)."""
    pb = arm.pose.bones
    c = pb[chain_bone].constraints["IK"]
    rest = arm.matrix_world @ arm.data.bones[mid_bone].head_local

    def err(ang):
        c.pole_angle = math.radians(ang)
        bpy.context.view_layer.update()
        return ((arm.matrix_world @ pb[mid_bone].head) - rest).length

    best = min((err(a), a) for a in [x * coarse_step for x in range(int(-180 / coarse_step), int(180 / coarse_step))])
    a0 = best[1]
    best = min([best] + [(err(a0 + k * fine_step), a0 + k * fine_step) for k in range(-8, 9)])
    c.pole_angle = math.radians(best[1])
    bpy.context.view_layer.update()
    return best[1], round(best[0] * 1000, 2)


def lock_gap_mm(arm, chain_bone, lock):
    """Distance between the tail of the IK chain's last bone and its lock, in millimetres (current frame)."""
    tail = arm.matrix_world @ arm.pose.bones[chain_bone].tail
    return (tail - lock.matrix_world.translation).length * 1000
