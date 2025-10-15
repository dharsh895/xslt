from lxml import etree
xml = etree.parse("students.xml")
xslt = etree.parse("students.xsl")
transform = etree.XSLT(xslt)
result = transform(xml)
result.write("students.html", pretty_print=True)
print("Transformation complete. Check output.html")