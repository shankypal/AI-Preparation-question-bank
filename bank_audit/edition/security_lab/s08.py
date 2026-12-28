from html import escape

def paragraph(text):
    return "<p>" + escape(text, quote=True) + "</p>"

assert paragraph("<b>A & B</b>") == "<p>&lt;b&gt;A &amp; B&lt;/b&gt;</p>"
