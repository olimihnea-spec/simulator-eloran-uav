# eLoran UAV Simulator – altitude effect on the ground wave

![eLoran system](aplicatie/imagini/eloran_interfata_en.webp)

Streamlit research application: how the delay of the eLoran signal (100 kHz, ground wave) changes
when the receiver flies at drone altitude over poorly conducting mountainous terrain (Parâng Mountains, Romania).

**Live app:** https://simulator-eloran-uav.streamlit.app/

**Author:** Adjunct Professor Dr. Oliviu-Mihnea Gămulescu, “Constantin Brâncuși” University of Târgu Jiu, Romania
(Web of Science ResearcherID RRY-8528-2026).

## Contents
- **3D view**: Parâng terrain, a drone above Păpușa Peak and a car on the ground, with WGS84 coordinates,
  altitude above sea level, height above ground and the estimated eLoran error.
- **AI daily simulation**: thousands of new random situations every day; a machine-learning emulator learns from all days
  and maps the highest height above ground that keeps the 95 % eLoran error under 10 m or 20 m.
- **Calculator**: DeMinco height-gain factor (NTIA 86-203), computed live.
- **Homogeneous ground**: precomputed LFMF (ITU-R P.368) and GRWAVE results.
- **Chain 7990**: geometry of the former Loran-C stations, used only as a hypothetical example.
- **Parâng terrain**: Copernicus DEM GLO-30 and the radius within which the ground under the drone matters.
- **Research, rights, legislation, references, GDPR**: in the app tabs.

## How to cite
Gămulescu, O.-M. (2026). *eLoran UAV Simulator* (software). Zenodo. [https://doi.org/10.5281/zenodo.25688652](https://doi.org/10.5281/zenodo.25688652)
(all versions; v1.0.0: [10.5281/zenodo.25688653](https://doi.org/10.5281/zenodo.25688653))

## Registered research plan
OSF Registries, 27 Dec 2026: [https://doi.org/10.17605/OSF.IO/DR5TP](https://doi.org/10.17605/OSF.IO/DR5TP)

## Run locally
```
pip install -r requirements.txt
streamlit run aplicatie/app.py
```

## Limits
Working results, not yet confirmed by measurements. Ground classes come from the IGME5000 1:5M geological map
(data source: IGME5000 © BGR, Hannover, 2005; the map itself is not redistributed); conductivity values per class are
uncertain and varied in the simulation.
Teaching and research tool, not an operational navigation tool.

## Rights
Code: MIT licence. Scientific content and illustration: © 2026 Oliviu-Mihnea Gămulescu, all rights reserved
(academic use permitted with citation). Terrain: © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH
2014-2018 provided under COPERNICUS by the European Union and ESA (the repository holds only derived results).
The GRWAVE code is not included.
