name = "sami"
age = 35
salary = 800000.50
is_active = True

print(name)
print(type(name))
print(type(age))
print(type(salary))
print(type(is_active))
var_test = " sami naassaoui "
print (f"variable: '{var_test}'")
print (f"strip: '{var_test.strip()}'")
print (f"lower: '{var_test.strip().lower()}'")
print (f"upper: '{var_test.strip().upper()}'")
print (f"upper: '{var_test.strip().replace(" ", "_")}'")

nv_var="test: " + var_test.strip().replace(' ', '_')
print(nv_var)

csv_line="nom,prenom,age"
columns=csv_line.split(",")
print(f"les colonnes:{columns}")
print(f"premiere valeur : {columns[0]}")
