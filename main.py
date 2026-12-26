import os, shutil

# locate bundled ramen.png beside this file
here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, "ramen.png")

# resolve output dir (default /output)
outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# ensure output directory exists
os.makedirs(outdir, exist_ok=True)
dst = os.path.join(outdir, "entry.png")

# copy bytes
shutil.copyfile(src, dst)

# read back for validation
with open(dst, "rb") as f:
    data = f.read()

# size and PNG signature checks
content_ok = (
    1 <= len(data) <= 1048576
    and data[:8] == b"\x89PNG\r\n\x1a\n"
)

if not content_ok:
    raise ValueError("bad entry: size or signature invalid")

# best-effort extra copy to /output
if os.path.abspath(outdir) != "/output":
    try:
        os.makedirs("/output", exist_ok=True)
        shutil.copyfile(src, "/output/entry.png")
    except OSError:
        pass

print("entry written to", dst)
print(len(data))
