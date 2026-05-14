## Valmieras Tehnikuma robotikas info

### Modeļi

Mapē ./stl, ir daži noderīgi modeļi

#### Bateriju lādētāju turētajs

Šis bija mans otrais jebkad modelis Fusion360, varēju labāk, bet priekšs kā viņš ir domāts strādā ļoti labi. (fails charger.f3d)

### Skills2026

Mapē ./skills2026 is mūsu 2026 gada skills kods.

#### 1 uzdevums

Pirmais uzdevums bija izveidot robotu (salikt visu kopā), un pārbaudīt vai viss strādā.

#### 2 uzdevums

Otrajā uzdevumā bija jāseko līnijai. Mūsu kodā ir problēma, `drivetrain` no VexcodeV5 ir problēmas ar accuracy. No citām skolām klausoties, laikam labāk accuracy var dabūt nelietojot `drivetrain`. Nekādas citas problēmas nav.

#### 3 uzdevums

Trešajā uzdevumā bija:

1. Jāizbrauc uz vidu
2. Jāgriežs apkārt robots lidz redzam kādu kubu
3. Jāaizbrauc lidz tam
4. Jāpasaka ka atradām viņu, jāpabrauc atpakaļ 1m
5. un atsākas ar otro, lidz ir atrasti visi.
6. Tad kad ir atrasti visi, jābrauc atpakaļ atkal 1m
7. Jāgriežas meklējot jebkuru AprilTag, un jāaizbrauc lidz tam.

#### 4 uzdevums (fails ir 1621.py)

Ceturtajā uzdevumā bija jādara:

1. Atrodi SARKANO kubu
   → Paņem
   → Nogādā pie AprilTag 1

2. Atrodi ZILO kubu
   → Paņem
   → Nogādā pie AprilTag 1

3. Atrodi ZAĻO kubu
   → Paņem
   → Nogādā pie AprilTag 2

4. Brauc prom
   → Beigt

Šajā uzdevumā bija vairākas kļudas, tapēc baigi labi nesanāca.

1. Ātrumi bija nepareizi.
   Šeit bija jābūt kādiem 6- un 6+, neviss 16- un 6+.

```
left = 16-correction
right = 6+correction
```

2. Ekrāna centrs bija nepareizs, un bez pareiza offseta.  
   Trešajā uzdevumā ši baigi nebija problēma, bet šeit ir.  
   Vex AI vision ir 320x\*\*, bet mums ir 316/2, neviss 320/2.  
   Un, tapēc ka mūsu kamera bija kādi 20-30px no vidus, mums vajadzēja atņemt/pieskaitīt 20-30px pie centra.
