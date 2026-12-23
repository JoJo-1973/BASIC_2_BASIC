"""One-off helper: writes the XML templates of the COMX-35 backend (tools/testsuite/backends/comx35_xml/*.xml) from the five Emma 02
configurations the backend uses. A template keeps only the elements and the values Emma 02 reads; every comment and every blank line of the
source is dropped, and a one-line comment of the project says what the file is. The export (`suite.py comx35 --export`) reads the templates,
never the files of Emma. Run only when the elements of a configuration have to change:
  python3 tools/testsuite/make_comx35_xml_templates.py <Emma 02 folder>
Nothing of the Emma folder is copied into the repository except the elements and values written in the templates."""
import os, re, sys
SRC = {"box": "fdc-print-32k-80col.xml", "hsdc": "pal_high_speed_direct_connect.xml", "hsdc_ntsc": "ntsc_high_speed_direct_connect.xml",
       "bare_pal": "bare-pal.xml", "bare_ntsc": "bare-ntsc.xml"}
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "backends", "comx35_xml")
NOTE = "<!-- B2B template of the project: only the elements and values Emma 02 reads for this machine; written by tools/testsuite/make_comx35_xml_templates.py -->"
def strip(s):
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    lines = [l.rstrip(" \t\r") for l in s.replace("\r\n", "\n").split("\n")]
    lines = [l for l in lines if l.strip()]
    i = next(k for k, l in enumerate(lines) if l.startswith("<emmaconfig"))
    lines.insert(i, NOTE)
    return "\r\n".join(lines) + "\r\n"
def main():
    emma = sys.argv[1]
    os.makedirs(OUT, exist_ok=True)
    for k, fn in SRC.items():
        s = open(os.path.join(emma, "data", "Xml", "Comx", fn), encoding="utf-8", newline="").read()
        open(os.path.join(OUT, k + ".xml"), "w", encoding="utf-8", newline="").write(strip(s))
if __name__ == "__main__":
    main()
