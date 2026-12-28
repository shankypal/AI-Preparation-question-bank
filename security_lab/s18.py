def key(org, subject, acl_version, evidence_version, request_id):
    if not all((org, subject, acl_version, evidence_version, request_id)):
        raise PermissionError("scope missing")
    return org, subject, acl_version, evidence_version, request_id

k = key("A","x",1,3,"q1")
assert k != key("B","x",1,3,"q1")
assert k != key("A","x",2,3,"q1")
