"""Check a .glb before handing it to an editor. Plain Python 3, no packages.

    python3 check_glb.py work/desk.glb

Confirms the file is glTF 2.0 binary and self-contained, then lists its clips, cameras, meshes and
extensions. Exits with an error if there is no animation clip or no camera.
Original example code for the blender-scene-from-code skill. MIT licence.
"""
import json
import struct
import sys


def read_glb(path):
    with open(path, "rb") as handle:
        magic, version, length = struct.unpack("<4sII", handle.read(12))
        if magic != b"glTF" or version != 2:
            raise SystemExit("Not a glTF 2.0 binary file: magic %r, version %d" % (magic, version))
        chunk_length, chunk_type = struct.unpack("<I4s", handle.read(8))
        if chunk_type != b"JSON":
            raise SystemExit("First chunk is not JSON")
        return json.loads(handle.read(chunk_length).decode("utf-8")), length


def main():
    path = sys.argv[1]
    doc, length = read_glb(path)
    problems = []
    external = [item.get("uri") for item in doc.get("buffers", []) + doc.get("images", [])
                if item.get("uri") and not item["uri"].startswith("data:")]
    if external:
        problems.append("external files referenced: %s" % external)

    accessors = doc.get("accessors", [])
    print("glTF 2.0 binary, %.1f KB, generator: %s" % (length / 1024.0, doc.get("asset", {}).get("generator")))
    print("meshes %d, materials %d, images %d, nodes %d" % (
        len(doc.get("meshes", [])), len(doc.get("materials", [])), len(doc.get("images", [])), len(doc.get("nodes", []))))
    print("extensions used:", doc.get("extensionsUsed", []), "required:", doc.get("extensionsRequired", []))

    nodes = doc.get("nodes", [])
    for clip in doc.get("animations", []):
        seconds = max((accessors[s["input"]].get("max", [0])[0] for s in clip["samplers"]), default=0)
        moved = sorted({nodes[c["target"]["node"]].get("name", "?") for c in clip["channels"] if "node" in c["target"]})
        print("clip %r: %.3f s, %d channels, moves %s" % (clip.get("name"), seconds, len(clip["channels"]), moved))
    camera_names = [node.get("name") for node in nodes if "camera" in node]
    print("cameras:", camera_names)

    if not doc.get("animations"):
        problems.append("no animation clip")
    if not camera_names:
        problems.append("no camera")
    for problem in problems:
        print("PROBLEM:", problem)
    raise SystemExit(1 if problems else 0)


main()
