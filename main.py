
"""
Pyhton-da Sql istifadə etmək üçün öz daxili kitabxana olan
sqlite3 istifadə edirik.
"""
"""
conn vasitəsilə Students.db faylı ilə əlaqə yaradılır, cursor vasitəsi ilə
sql əməliyyatlarını icra edirik.
"""

import sqlite3
conn = sqlite3.connect("Students.db")
cursor = conn.cursor()



""" execute() istifadə edərək, sorğular icra edilir.
 Select sorğusu ilə Students cədvəlindən qiyməti
80-dən böyük olan tələbələrin adı, qiyməti seçilir,
 sonra isə for dövrü qurularaq bazadakı şərtə uyğun sətirlər çap edilir. 
 .fetchall() bazada verilmiş şərtə uyğun bütün dataları gətirir."""

cursor.execute("""
SELECT name, grade
FROM Students
WHERE grade > 80
""")
students = cursor.fetchall()
for row in students:
    print(row)







""" Bu sorğuda isə Students cədvəlindən yaşı 19-dan böyük, 
qiyməti 80-dən böyük olan bütün sətirlər seçilir. * operatoru bütün seçimlər üçün istifadə edilir.
WHERE isə şərtə uyğun sətirləin seçilməsində böyük rol oyanyır.
AND, hər iki tərəfdə verilən şərt doğru olduqda nəticə verir. """

cursor.execute("""
SELECT *
FROM Students
WHERE age >= 19 AND grade > 80
""")
students = cursor.fetchall()
for row in students:
    print(row)





""" Burda isə n_group sütunu 'B' dəyərinə malik olan və ya
yaşı 20-dən böyük sətirləri gətirir. OR, hər iki tərəfində verilən şərtdən yalnız biri
ödənərsə, həmin sətrə uyğun sətirləri qaytarır. """

cursor.execute("""
SELECT *
FROM Students
WHERE n_group = 'B' OR age > 20
""")
students = cursor.fetchall()
for row in students:
 print(row)




""" Bu sətirdə bazadan adı A hərfi ilə başlayan ad və qrup adlarını Students cədvəlindən seçir. 
LIKE operatoru ingilis dilində də tərcüməsi 'bənzəmək, oxşamaq' mənasını verir. 
Burda da LİKE eyni işi icra edir."""

cursor.execute("""
SELECT name, n_group
FROM Students
WHERE name LIKE 'A%'
""")
students = cursor.fetchall()
for row in students:
 print(row)





""" Bu sətirdə Students cədvəlindən adı L ilə başlayan, balı 80-dən böyük olan tələbələrin, 
ad və balı seçilir. """

cursor.execute("""
SELECT name, grade
FROM Students
WHERE name LIKE 'L%' AND grade > 80
""")
students = cursor.fetchall()
for row in students:
 print(row)





""" Bu sorğuda isə, iki AND operatoru işlənib.
WHERE sonrasında mörtərizə daxilində OR işlənilib.
OR, iki şərtdən biri ödəndiyi halda nəticə qaytarır.
Mörtərizə daxilində qrup adlarından adı B vəya A olanlar seçilir.
Bunlardan biri seçildikdən sonra, balı 80-dən böyük olan və
son olaraq isə adları içərisində a hərfi olan sətirlər birgə seçilir.
Bu üç AND şərti tam ödəndikdə və bazada data olduqda, bu sorğu nəticə qaytarır.
 """

cursor.execute("""
SELECT *
FROM Students
WHERE (n_group = 'A' OR n_group = 'B')
AND grade > 80
AND name LIKE '%a%'
""")
students = cursor.fetchall()
for row in students:
 print(row)
conn.close()