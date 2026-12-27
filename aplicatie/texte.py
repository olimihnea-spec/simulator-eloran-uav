"""texte.py - textele statice ale aplicatiei (autor, drepturi, legislatie, bibliografie, GDPR).

Ce face : tine textele in Markdown, separat de logica aplicatiei.
Citeste : nimic.  Scrie: nimic.
Apelat de: app.py
"""

AUTOR = """
**Prof. Asociat Dr. Oliviu-Mihnea Gămulescu**
Universitatea „Constantin Brâncuși” din Târgu Jiu

Web of Science ResearcherID: RRY-8528-2026
[Pagina academică](https://olimihnea-spec.github.io)
"""

CERCETARE = """
### Cercetarea
Proiect independent de cercetare al autorului (decembrie 2026). Studiem cum se schimbă
întârzierea semnalului eLoran (100 kHz, undă de sol) când receptorul nu stă la sol, ci zboară
la altitudinea unei drone, peste relief muntos slab conductor (Munții Parâng, Gorj).

**Ce am constatat până acum (rezultate de lucru, neconfirmate prin măsurători):**
- efectul altitudinii depinde aproape numai de solul de sub antenă, nu de distanța până la stație;
- trei metode independente concordă (LFMF, GRWAVE și formula DeMinco, cu diferențe de 1–10 %);
- dacă solul e același spre toate stațiile, efectul îl preia ceasul receptorului; dacă solul
  diferă pe direcții, eroarea orizontală crește cu altitudinea (zeci până la sute de metri în scenarii sintetice extreme);
- solul contează pe o rază care crește cu altitudinea (verificat numeric cu teorema compensației): la 1000 m
  ~1/2 din efect vine din primul kilometru și ~3/4 din primii 5 km; la Păpușa, cu această pondere, eroarea
  orizontală estimată este ~1 m la 500 m și ~35 m la 1000 m (regulă de sol ilustrativă).

**Ce rămâne deschis:** conductivitatea măsurată a solului în zonă, câmpul apropiat (altitudini mici, ~120 m)
și validarea prin zbor.
"""

DREPTURI = """
### Drepturi de autor
© 2026 Oliviu-Mihnea Gămulescu. Toate drepturile asupra conținutului științific (texte,
rezultate, figuri, ilustrația de deschidere) sunt rezervate autorului, conform Legii nr. 8/1996
privind dreptul de autor și drepturile conexe. Utilizarea în scop academic este permisă cu
citarea sursei.

Codul aplicației este distribuit sub licența MIT (fișierul `LICENSE` din depozit).

**Cum se citează:** Gămulescu, O.-M. (2026). *Simulator eLoran UAV – efectul altitudinii asupra
undei de sol* [aplicație software]. Universitatea „Constantin Brâncuși” din Târgu Jiu.

**Planul de cercetare înregistrat (OSF Registries, 27.12.2026):** Gămulescu, O.-M. (2026). *Altitude dependence of eLoran
ground-wave delay for UAV receivers over low-conductivity mountainous terrain: study plan.*
[https://doi.org/10.17605/OSF.IO/DR5TP](https://doi.org/10.17605/OSF.IO/DR5TP)

**Date terțe:**
- Relief: Copernicus DEM GLO-30. © DLR e.V. 2010-2014 și © Airbus Defence and Space GmbH
  2014-2018, furnizat în cadrul programului COPERNICUS de Uniunea Europeană și ESA.
  Aplicația conține doar rezultate derivate, nu datele DEM.
- GRWAVE (versiunea PC CCIR 1990) a fost rulat local; codul lui nu este redistribuit.
- Recomandările ITU-R sunt citate, nu redistribuite.
"""

LEGISLATIE = """
### Cadrul legal și normativ
**Protecția datelor și drepturi de autor**
- Regulamentul (UE) 2016/679 (Regulamentul general privind protecția datelor, GDPR).
- Legea nr. 190/2018 privind măsuri de punere în aplicare a Regulamentului (UE) 2016/679.
- Legea nr. 8/1996 privind dreptul de autor și drepturile conexe.

**Drone (sisteme de aeronave fără pilot)**
- Regulamentul delegat (UE) 2019/945 privind sistemele de aeronave fără pilot.
- Regulamentul de punere în aplicare (UE) 2019/947 privind normele și procedurile pentru
  operarea aeronavelor fără pilot.
- Regulamentul de punere în aplicare (UE) 2021/664 privind un cadru de reglementare pentru U-space.

**Date de observare a Pământului**
- Regulamentul delegat (UE) nr. 1159/2013 privind accesul la datele Copernicus.

**Propagare radio (recomandări tehnice)**
- ITU-R P.368-10 (08/2022), *Ground-wave propagation prediction method for frequencies between 10 kHz and 30 MHz*.
- ITU-R P.832-4 (2015), *World Atlas of Ground Conductivities*.

*Aplicația este un instrument didactic și de cercetare. Nu este un instrument operațional de
navigație și nu înlocuiește procedurile aprobate pentru zbor.*
"""

BIBLIOGRAFIE = """
### Bibliografie
1. Blazyk, J., Diggle, D. (2007). *Computer Modeling of Loran-C Additional Secondary Factors*
   (programul BALOR). ILA-36, Orlando, FL, octombrie 2007. Ohio University, Avionics Engineering Center.
2. Boian, V.-I., Palcu, M., Popa, I., Scrădeanu, D. (2019). Modelling geological structure in the
   southern part of Suhard Mountains using electrical vertical surveys and continuous coring
   boreholes. *Revista Minelor / Mining Revue*, 25(4).
3. DeMinco, N. (1986). *Ground-wave Analysis Model for MF Broadcast Systems*. NTIA Report 86-203.
   U.S. Department of Commerce.
4. Hill, D.A. (1982). *HF Ground Wave Propagation over Forested and Built-up Terrain*. NTIA Report 82-114.
5. Hufford, G.A. (1952). An integral equation approach to the problem of wave propagation over an
   irregular surface. *Quarterly of Applied Mathematics*, 9, 391.
6. ITU-R (2022). Recommendation P.368-10. Ground-wave propagation prediction method for
   frequencies between 10 kHz and 30 MHz. Geneva: ITU.
7. ITU-R (2015). Recommendation P.832-4. World Atlas of Ground Conductivities. Geneva: ITU.
8. Millington, G. (1949). Ground-wave propagation over an inhomogeneous smooth earth.
   *Proceedings of the IEE*, 96, Part III, 53–64.
9. Ott, R.H., Vogler, L.E., Hufford, G.A. (1979). *Ground Wave Propagation over Irregular,
   Inhomogeneous Terrain: Comparisons of Calculations and Measurements*. NTIA Report TR-79-20.
10. Popescu, R., Vespremeanu-Stroe, A., Onaca, A., Cruceru, N. (2015). Permafrost research in the
    granitic massifs of Southern Carpathians (Parâng Mountains). *Zeitschrift für Geomorphologie*, 59(1), 1–20.
11. Wait, J.R. (1961). On the theory of mixed-path ground-wave propagation on a spherical earth.
    *Journal of Research of the National Bureau of Standards – D. Radio Propagation*, 65D(4), 401.

**Software și date:** LFMF (NTIA, implementarea ITU-R P.368); GRWAVE (CCIR, versiunea PC 1990);
Copernicus DEM GLO-30.
"""

GDPR = """
### Confidențialitate și protecția datelor (GDPR)
- **Aplicația nu colectează date cu caracter personal.** Nu are formulare, conturi, cookie-uri
  proprii sau încărcare de fișiere. Valorile alese în calculator nu se salvează.
- **Datele afișate** sunt rezultate de modelare fizică și coordonate publice ale unor stații radio
  istorice. Nu conțin date despre persoane.
- **Găzduirea:** aplicația rulează pe Streamlit Community Cloud. Furnizorul platformei poate
  prelucra date tehnice de acces (de exemplu adresa IP), conform propriei politici de
  confidențialitate. Autorul nu are acces la aceste date și nu le folosește.
- **Drepturile dumneavoastră** (acces, rectificare, ștergere, opoziție) sunt cele prevăzute de
  Regulamentul (UE) 2016/679 și de Legea nr. 190/2018. Plângeri se pot adresa Autorității
  Naționale de Supraveghere a Prelucrării Datelor cu Caracter Personal (ANSPDCP).
- Contact: prin pagina academică a autorului.
"""
