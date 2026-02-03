def create_employee(name):
    return {"name": name, "status": "active"}
def has_access(employee):
    return employee["status"] == "active"
def deactivate_employee(employee):
    employee["status"] = "inactive"
    return employee