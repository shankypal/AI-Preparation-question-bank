def reviewed(server, tool, revision, catalog):
    return (server, tool, revision) in catalog

catalog = {("crm-prod","ticket_read","r3")}
assert reviewed("crm-prod","ticket_read","r3",catalog)
assert not reviewed("crm-test","ticket_read","r3",catalog)
assert not reviewed("crm-prod","ticket_read","r4",catalog)
