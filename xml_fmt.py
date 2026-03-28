#!/usr/bin/env python3
"""xml_fmt - Format and query XML files."""
import sys, xml.dom.minidom, xml.etree.ElementTree as ET
if __name__ == "__main__":
    if len(sys.argv) < 2: print("Usage: xml_fmt <file> [xpath]"); sys.exit(1)
    if len(sys.argv) == 2:
        with open(sys.argv[1]) as f: print(xml.dom.minidom.parseString(f.read()).toprettyxml(indent="  "))
    else:
        tree = ET.parse(sys.argv[1])
        for el in tree.findall(sys.argv[2]):
            print(el.text if el.text else ET.tostring(el, encoding="unicode"))
