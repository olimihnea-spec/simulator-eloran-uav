# Simulator eLoran UAV – efectul altitudinii asupra undei de sol

![Sistem eLoran](aplicatie/imagini/eloran_interfata.webp)

Aplicație Streamlit de cercetare: cum se schimbă întârzierea semnalului eLoran (100 kHz, undă de sol)
când receptorul zboară la altitudinea unei drone, peste relief muntos slab conductor (Munții Parâng, Gorj).

**Autor:** Prof. Asociat Dr. Oliviu-Mihnea Gămulescu, Universitatea „Constantin Brâncuși” din Târgu Jiu
(Web of Science ResearcherID RRY-8528-2026).

## Conținut
- **Calculator**: factorul de înălțime DeMinco (NTIA 86-203), calculat în direct.
- **Sol omogen**: rezultate precalculate LFMF (ITU-R P.368) și GRWAVE.
- **Lanțul 7990**: geometria fostelor stații Loran-C, folosită doar ca exemplu ipotetic.
- **Relief Parâng**: Copernicus DEM GLO-30 și raza pe care contează solul de sub dronă.
- **Cercetarea, drepturile, legislația, bibliografia, GDPR**: în filele aplicației.

## Planul de cercetare înregistrat
OSF Registries, 27.12.2026: [https://doi.org/10.17605/OSF.IO/DR5TP](https://doi.org/10.17605/OSF.IO/DR5TP)

## Rulare locală
```
pip install -r requirements.txt
streamlit run aplicatie/app.py
```

## Limite
Rezultate de lucru, neconfirmate prin măsurători. Regula altitudine → conductivitate este ilustrativă.
Instrument didactic și de cercetare, nu instrument operațional de navigație.

## Drepturi
Cod: licența MIT. Conținut științific și ilustrație: © 2026 Oliviu-Mihnea Gămulescu, toate drepturile rezervate
(utilizare academică permisă cu citarea sursei). Relief: © DLR e.V. 2010-2014 și © Airbus Defence and Space GmbH
2014-2018, furnizat în cadrul programului COPERNICUS de Uniunea Europeană și ESA (în depozit sunt doar rezultate derivate).
Codul GRWAVE nu este inclus.
