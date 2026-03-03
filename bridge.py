import sqlite3
import pathlib
import owlready2
# We need 'types' to handle the dynamic class creation from the TTL
import types 

# 1. Initialize the World and Ontology
world = owlready2.World()
onto_iri = "http://corporate.org/ontology"
onto = world.get_ontology(onto_iri)

# 2. Load the .ttl using the 'with' block to satisfy Owlready2's storage rules
with onto:
    print("--- Loading Ontology ---")
    graph = world.as_rdflib_graph()
    graph.parse("corporate_model.ttl", format="turtle")
    
    # Explicitly define the base classes and properties so Python recognizes them
    # This prevents the "NoneType object is not callable" error
    class Thing(owlready2.Thing): pass
    class Employee(Thing): namespace = onto
    class Department(Thing): namespace = onto
    class Project(Thing): namespace = onto
    class worksIn(owlready2.ObjectProperty): namespace = onto
    class manages(owlready2.ObjectProperty): namespace = onto
    class isParticipantOf(owlready2.ObjectProperty): namespace = onto
    class ProjectParticipant(Thing): namespace = onto

    # 3. Connect to SQLite
    db_path = pathlib.Path("corporate.db")
    if not db_path.exists():
        print("Error: corporate.db not found!")
        exit()
        
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # 4. Mapping Logic
    print("--- Mapping Database to Ontology ---")
    
    # Create Departments
    cursor.execute("SELECT dept_id, dept_name FROM departments")
    for d_id, d_name in cursor.fetchall():
        d_inst = Department(f"dept_{d_id}")
        d_inst.label = d_name

    # Create Projects and link to Depts
    cursor.execute("SELECT project_id, project_name, managing_dept_id FROM projects")
    for p_id, p_name, m_dept_id in cursor.fetchall():
        p_inst = Project(f"proj_{p_id}")
        p_inst.label = p_name
        # Find the dept instance we just created
        dept = world.search_one(iri=f"*{onto_iri}#dept_{m_dept_id}")
        if dept:
            dept.manages.append(p_inst)

    # Create Employees and link to Depts
    cursor.execute("SELECT emp_id, emp_name, dept_id FROM employees")
    for e_id, e_name, d_id in cursor.fetchall():
        e_inst = Employee(f"emp_{e_id}")
        e_inst.label = e_name
        dept = world.search_one(iri=f"*{onto_iri}#dept_{d_id}")
        if dept:
            e_inst.worksIn.append(dept)

    # 5. The Reasoner
    print("\n--- Starting Semantic Reasoner (HermiT) ---")
    # This triggers the Java-based reasoner inside your Docker container
    owlready2.sync_reasoner(world)
    print("Reasoning complete.\n")

    # 6. The Results
    alice = world.search_one(label="Alice")
    if alice:
        print(f"Results for {alice.label}:")
        # Check if she is now a ProjectParticipant (Inferred by the reasoner)
        is_pp = ProjectParticipant in alice.is_a
        print(f" - Is Project Participant? {is_pp}")
        # Show which projects she is involved in via the Property Chain
        print(f" - Inferred Projects: {[p.label for p in alice.isParticipantOf]}")

    conn.close()