"""texte.py - static texts of the app (author, rights, legislation, references, GDPR), in English.

Ce face : keeps the Markdown texts separate from the app logic (Romanian original: arhiva_app_ro_27decembrie2026/).
Citeste : nothing.  Scrie: nothing.
Apelat de: app.py
"""

AUTOR = """
**Adjunct Professor Dr. Oliviu-Mihnea Gămulescu**
“Constantin Brâncuși” University of Târgu Jiu, Romania

Web of Science ResearcherID: RRY-8528-2026
[Academic page](https://olimihnea-spec.github.io)
"""

CERCETARE = """
### The research
Independent research project of the author (December 2026). We study how the delay of the
eLoran signal (100 kHz, ground wave) changes when the receiver is not on the ground but flies
at drone altitude over low-conductivity mountainous terrain (Parâng Mountains, Gorj, Romania).

**Findings so far (working results, not yet confirmed by measurements):**
- the altitude effect depends almost only on the ground beneath the antenna, not on the distance to the station;
- three independent methods agree (LFMF, GRWAVE and the DeMinco formula, with differences of 1–10 %);
- if the ground is the same towards all stations, the receiver clock absorbs the effect; if the ground
  differs by direction, the horizontal error grows with altitude (tens to hundreds of metres in extreme synthetic scenarios);
- the ground matters within a radius that grows with altitude (checked numerically with the compensation theorem):
  at 1000 m, about 1/2 of the effect comes from the first kilometre and about 3/4 from the first 5 km; at Păpușa Peak,
  with this weighting and ground classes from geology (IGME5000), the estimated horizontal error is below 1 m at 500 m
  and about 30 m at 1000 m (about 38 m at the car point);
- the compensation method has an intrinsic bias of about 0.03 µs: usable at 1000 m (about 6 %), not at 120 m;
- with ground classes from geology (IGME5000) instead of the altitude rule, the error changes markedly in places
  (e.g. at the car point at 1000 m: about 38 m instead of about 14 m); what matters most is where each rock type lies
  relative to the stations (Sobol analysis).

**Still open:** measured ground conductivity in the area, an exact solver for low altitudes (about 120 m)
and flight validation.
"""

DREPTURI = """
### Copyright
© 2026 Oliviu-Mihnea Gămulescu. All rights to the scientific content (texts, results, figures,
opening illustration) are reserved by the author, under Romanian Law no. 8/1996 on copyright
and related rights. Academic use is permitted with citation of the source.

The application code is released under the MIT licence (file `LICENSE` in the repository).

**How to cite:** Gămulescu, O.-M. (2026). *eLoran UAV Simulator – altitude effect on the ground wave*
[software application]. “Constantin Brâncuși” University of Târgu Jiu. Zenodo.
[https://doi.org/10.5281/zenodo.25688652](https://doi.org/10.5281/zenodo.25688652)
(all versions; version 1.0.0: [10.5281/zenodo.25688653](https://doi.org/10.5281/zenodo.25688653))

**Registered research plan (OSF Registries, 27 Dec 2026):** Gămulescu, O.-M. (2026). *Altitude dependence of eLoran
ground-wave delay for UAV receivers over low-conductivity mountainous terrain: study plan.*
[https://doi.org/10.17605/OSF.IO/DR5TP](https://doi.org/10.17605/OSF.IO/DR5TP)

**Third-party data:**
- Terrain: Copernicus DEM GLO-30. © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH
  2014-2018 provided under COPERNICUS by the European Union and ESA. The application contains
  only derived (resampled) products, not the original DEM tiles.
- GRWAVE (CCIR PC version, 1990) was run locally; its code is not redistributed.
- Geology: Data source: IGME5000 © BGR, Hannover, 2005 (Asch, K., The 1:5 Million International Geological Map
  of Europe and Adjacent Areas, doi:10.25928/igme-5000). Used locally to classify rock types; the map and its
  derived class grid are not redistributed, only the resulting error estimates.
- ITU-R Recommendations are cited, not redistributed.
"""

LEGISLATIE = """
### Legal and normative framework
**Data protection and copyright**
- Regulation (EU) 2016/679 (General Data Protection Regulation, GDPR).
- Romanian Law no. 190/2018 on measures implementing Regulation (EU) 2016/679.
- Romanian Law no. 8/1996 on copyright and related rights.

**Drones (unmanned aircraft systems)**
- Commission Delegated Regulation (EU) 2019/945 on unmanned aircraft systems.
- Commission Implementing Regulation (EU) 2019/947 on the rules and procedures for the
  operation of unmanned aircraft.
- Commission Implementing Regulation (EU) 2021/664 on a regulatory framework for the U-space.

**Earth observation data**
- Commission Delegated Regulation (EU) No 1159/2013 on access to Copernicus data.

**Radio propagation (technical recommendations)**
- ITU-R P.368-10 (08/2022), *Ground-wave propagation prediction method for frequencies between 10 kHz and 30 MHz*.
- ITU-R P.832-4 (2015), *World Atlas of Ground Conductivities*.

*This application is a teaching and research tool. It is not an operational navigation tool
and does not replace approved flight procedures.*

**Disclaimer.** The application and its results are provided “as is”, for teaching and research only,
without any warranty of accuracy, completeness or fitness for a particular purpose. They are model results,
not measurements, and must not be used to plan, conduct or certify flights or navigation. The author and
“Constantin Brâncuși” University of Târgu Jiu accept no liability for any use of the application or its results.
The application is independent and is not affiliated with, endorsed by or operated on behalf of any space agency,
navigation-service provider or data provider named in it; their names appear only to credit sources.
"""

BIBLIOGRAFIE = """
### References
1. Asch, K. (2005). *The 1:5 Million International Geological Map of Europe and Adjacent Areas (IGME 5000)*.
   BGR, Hannover. doi:10.25928/igme-5000
2. Blazyk, J., Diggle, D. (2007). *Computer Modeling of Loran-C Additional Secondary Factors*
   (BALOR program). ILA-36, Orlando, FL, October 2007. Ohio University, Avionics Engineering Center.
3. Boian, V.-I., Palcu, M., Popa, I., Scrădeanu, D. (2019). Modelling geological structure in the
   southern part of Suhard Mountains using electrical vertical surveys and continuous coring
   boreholes. *Revista Minelor / Mining Revue*, 25(4).
4. DeMinco, N. (1986). *Ground-wave Analysis Model for MF Broadcast Systems*. NTIA Report 86-203.
   U.S. Department of Commerce.
5. Hill, D.A. (1982). *HF Ground Wave Propagation over Forested and Built-up Terrain*. NTIA Report 82-114.
6. Hufford, G.A. (1952). An integral equation approach to the problem of wave propagation over an
   irregular surface. *Quarterly of Applied Mathematics*, 9, 391.
7. ITU-R (2022). Recommendation P.368-10. Ground-wave propagation prediction method for
   frequencies between 10 kHz and 30 MHz. Geneva: ITU.
8. ITU-R (2015). Recommendation P.832-4. World Atlas of Ground Conductivities. Geneva: ITU.
9. Millington, G. (1949). Ground-wave propagation over an inhomogeneous smooth earth.
   *Proceedings of the IEE*, 96, Part III, 53–64.
10. Ott, R.H., Vogler, L.E., Hufford, G.A. (1979). *Ground Wave Propagation over Irregular,
   Inhomogeneous Terrain: Comparisons of Calculations and Measurements*. NTIA Report TR-79-20.
11. Popescu, R., Vespremeanu-Stroe, A., Onaca, A., Cruceru, N. (2015). Permafrost research in the
    granitic massifs of Southern Carpathians (Parâng Mountains). *Zeitschrift für Geomorphologie*, 59(1), 1–20.
12. Wait, J.R. (1961). On the theory of mixed-path ground-wave propagation on a spherical earth.
    *Journal of Research of the National Bureau of Standards – D. Radio Propagation*, 65D(4), 401.

**Software and data:** LFMF (NTIA, implementation of ITU-R P.368); GRWAVE (CCIR, PC version 1990);
Copernicus DEM GLO-30.
"""

GDPR = """
### Privacy and data protection (GDPR)
- **The application does not collect personal data.** It has no forms, accounts, own cookies
  or file uploads. The values chosen in the calculator are not stored.
- **The data shown** are physical modelling results and public coordinates of historical radio
  stations. They contain no data about persons.
- **Hosting:** the application runs on Streamlit Community Cloud. The platform provider may
  process technical access data (for example the IP address) under its own privacy policy.
  The author has no access to these data and does not use them.
- **Your rights** (access, rectification, erasure, objection) are those provided by
  Regulation (EU) 2016/679 and Romanian Law no. 190/2018. Complaints may be addressed to the
  Romanian National Supervisory Authority for Personal Data Processing (ANSPDCP).
- Contact: through the author's academic page.
"""
