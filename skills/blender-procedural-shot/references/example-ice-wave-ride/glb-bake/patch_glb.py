"""Turn the exporter's BK_* materials (baked texture as base colour) into emissive-only baked materials:
black base, emissive = baked texture, KHR_materials_emissive_strength E, KHR_materials_specular 0, double sided.
Ice chunks get alpha blending. Usage: python3 patch_glb.py in.glb out.glb"""
import json, struct, sys

E = 2.0
ICE_ALPHA = 0.88
src, dst = sys.argv[1], sys.argv[2]
data = open(src, "rb").read()
magic, ver, length = struct.unpack_from("<III", data, 0)
jlen, jtype = struct.unpack_from("<II", data, 12)
js = json.loads(data[20:20 + jlen].decode("utf8").rstrip(" \x00"))
rest = data[20 + jlen:]

n = 0
for m in js.get("materials", []):
    name = m.get("name", "")
    if not name.startswith("BK_"):
        continue
    tex = m.get("pbrMetallicRoughness", {}).get("baseColorTexture")
    if tex is None:
        print("no texture on", name)
        continue
    ice = name.startswith("BK_ICE_")
    m.clear()
    m["name"] = name
    m["pbrMetallicRoughness"] = {"baseColorFactor": [0, 0, 0, ICE_ALPHA if ice else 1.0], "metallicFactor": 0.0, "roughnessFactor": 1.0}
    m["emissiveTexture"] = tex
    m["emissiveFactor"] = [1.0, 1.0, 1.0]
    m["extensions"] = {"KHR_materials_emissive_strength": {"emissiveStrength": E},
                       "KHR_materials_specular": {"specularFactor": 0.0, "specularColorFactor": [0.0, 0.0, 0.0]}}
    m["doubleSided"] = True
    if ice:
        m["alphaMode"] = "BLEND"
    n += 1
used = set(js.get("extensionsUsed", []))
used.update(["KHR_materials_emissive_strength", "KHR_materials_specular"])
js["extensionsUsed"] = sorted(used)
jb = json.dumps(js, separators=(",", ":")).encode("utf8")
jb += b" " * ((4 - len(jb) % 4) % 4)
out = struct.pack("<III", magic, ver, 12 + 8 + len(jb) + len(rest)) + struct.pack("<II", len(jb), jtype) + jb + rest
open(dst, "wb").write(out)
print("patched", n, "materials;", len(out), "bytes; extensionsRequired", js.get("extensionsRequired"))
