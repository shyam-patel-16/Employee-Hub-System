def before_save(doc, method):
    doc.full_name = f"{doc.first_name or ''} {doc.last_name or ''}".strip()