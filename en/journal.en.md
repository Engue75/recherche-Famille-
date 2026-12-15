<!--
Template for an entry (most recent at the bottom, under the heading of its day):

## YYYY-MM-DD

### Short title of the discovery or change

Discovery · Files: HISTOIRE.md §x.y

- [FACT] What was seen, with the source as a link.
- [TO BE VERIFIED] / [HYPOTHESIS] as appropriate.

> [!NOTE]
> The remark: a limit, a point of caution or the next lead.

Possible types, separated by a comma: Discovery, Correction, Update, New document, Map, Folder, Lead.
After any change: ./journal.sh (web page + PDF + copy to the Desktop).
-->

# Chronological Journal St Leger

Research on Grove / Tullaghanbrogue (Co. Kilkenny, Ireland) and the St Leger family. Each discovery, correction or new document is recorded under its date, from oldest to most recent.

Statuses: [FACT] seen in the source · [TO BE VERIFIED] plausible, not confirmed · [HYPOTHESIS] deduction without a source. The gold frame under each entry is the remark: a limit, a point of caution or the next lead.

## 2026-09-28

### The point sent is a protected monument

Discovery · Files: CADRE_LEGAL.md

- [FACT] The point sent by Engue's father (52.600940, -7.328378) falls on the moated site SMR KK023-031004, townland of Grove, parish of Tullaghanbrogue, barony of Shillelogher.
- [FACT] It is the deserted medieval village of Tullaghanbrogue, entered in the Record of Monuments and Places (RMP) of County Kilkenny in 1996 (KK023-030, -031, -032).
- [FACT] Acts of 1987 and 1994 read on [irishstatutebook.ie](https://www.irishstatutebook.ie/eli/1987/act/17/enacted/en/html): on a registered monument, possessing a detector is an offence; elsewhere, searching for archaeological objects requires ministerial consent.

> [!NOTE]
> Consequence for the whole folder: historical and genealogical research only, with no targets and no prospecting advice.

### The history of the manor and the place names

Discovery · Files: HISTOIRE.md, TOPONYMIE.md, data/toponymes.geojson

- [FACT] Anglo-Norman manor founded by William de St Leger: charters of St Thomas's Abbey, 1202-1230.
- [FACT] The St Leger family hold it until the confiscation of 1653. Inquisitions of 1607 and 1626-7 read in the Latin text.
- [FACT] In 1666, the lands are granted to Joseph Cuffe: this is the origin of the Desart estate.
- 50 place names recorded (logainm.ie, Carrigan).

> [!NOTE]
> Main source: Carrigan, *History and Antiquities of the Diocese of Ossory* (1905), vol. 3, re-read in the [full text](https://archive.org/download/historyantiquiti0003revw/historyantiquiti0003revw_djvu.txt). One date corrected along the way: the charter of the Cistercian grange is of 1221-1229 (confirmed in 1252).

### 43 sources catalogued

New document · Files: SOURCES.md

- 43 sources in 9 categories (archaeology, old maps, archives, folklore, etc.), with the address, the access tested and the licence.
- [FACT] The 1996 Kilkenny RMP proves the registration of the Grove complex.

> [!NOTE]
> No open LiDAR survey covers the point (9 Geological Survey indexes checked). Several sites block automated requests: they must be opened in an ordinary browser.

### The monuments around Grove

Discovery · Files: SITES.md, data/monuments.geojson

- [FACT] The Grove complex has 10 entries in the archaeological register (SMR): motte, moated site, enclosure, deserted village, church, and the tomb of a St Leger, lord of Tullaghanbrogue (Oliver, in Carrigan's reading), who died on 5 September 1597, and of Ellen Comerford, his wife.
- 134 monuments within a 5 km radius and 5 buildings in the National Inventory of Architectural Heritage (NIAH).
- Folklore collected in 1937-1938 in 3 schools (dúchas.ie).

> [!NOTE]
> The treasure tales in the folklore are kept as folk-tale motifs, with no location at all.

### The two St Leger castles and the dispossession

Discovery, Correction · Files: HISTOIRE.md §4.6

Re-read in Carrigan 1905, vol. 3, pp. 386-389:

- [FACT] In 1607, Edmund St Leger holds two castles: Tullaghanbroge and Lyslonyn, the present Desart.
- [FACT] 1653: confiscation from George and Patrick St Leger, "Irish Papists". 1654: they are sentenced to transplantation to Connaught.
- [FACT] 20 April 1691: Geoffry St Leger "of Dizart" and Patrick St Leger "of Tullaghene" are outlawed as Jacobites.
- [FACT] Carrigan notes that in Irish the name is pronounced "Sallinger".

> [!NOTE]
> Section written after the exchange with the family. It does not prove a link between Engue's family and these St Leger. Correction: Desart Court burned in February 1923 (IRA), not in 1928.

### A summary to share and an interactive map

New document, Map · Files: SYNTHESE.md, Grove-Tullaghanbrogue-St-Leger.pdf, plan-grove.svg, carte.html, README.md

- Summary of 6 A4 pages, with a scale plan of the site.
- Satellite map: 134 monuments in 6 categories, 75 protection zones, 50 place names, 20 NIAH buildings, one sheet per point with a link to the official record.
- An index of the folder (README).

> [!NOTE]
> The map does not allow adding points or exporting a GPS track, by design.

## 2026-09-29

### The folder becomes a separate project, the map goes online

Folder, Map · Files: deploy.sh, CLAUDE.md, llms.txt

- The folder leaves the detection app project for its own private repository.
- The map is published: <https://carte-grove-production.up.railway.app>

> [!NOTE]
> Nothing is shared any more with the detection app: no code, no data, no hosting.

### Down Survey: the St Leger lands in 1641 and their new master

Discovery, Correction · Files: HISTOIRE.md §5.1, SOURCES.md, TOPONYMIE.md, SYNTHESE.md

Read on [downsurvey.ie](https://www.downsurvey.ie/) (map of the barony of Shillelogher, [register of lands, page 407](https://www.downsurvey.ie/down-survey-of-ireland-data-prep/data/output/bsd/images/full/QRO_1_1_3_12_Page407.jpg)) and in the 1659 census (Pender, Irish Manuscripts Commission):

- [FACT] George St Leger, "Irish papist": Tullaghane, 876 acres, and Lislonen, 520 acres, given to Joseph Cuffe. Carrigan's figures are found again to the acre.
- [FACT] Patrick St Leger: Petennytewke (Derrin), same fate.
- [FACT] The map of the barony is dated 1657 by its cartouche ("By Lt Draper Admeasured 1657"), and not 1655-6.
- [FACT] In 1659, Tulleghane has 86 inhabitants and no named notable. A "George St Leger gent" lives at Killfane, in the barony of Gowran.

> [!NOTE]
> [TO BE VERIFIED] Is the George of Killfane the same as the one of Tullaghanbrogue? Trap spotted: the "1670" field in the site's database is wrong for Grove (it repeats the St Leger). Always open the register image.

### Old maps: links rather than an overlay

Map · Files: carte.html

- Links to the 1839 Ordnance Survey map, the 1657 Down Survey map and the official monuments map, centred on Grove.

> [!NOTE]
> The National Library of Scotland requires written agreement before its 1839 map is overlaid on a public site; the official Irish version is paid for. If we want the overlay, we must first write to the NLS.

### The name after 1691: nobody left at Grove, bearers around Inistioge

Discovery, Correction · Files: HISTOIRE.md §4.6, §6.2 bis, §6.3, §6.3 ter, SOURCES.md, SYNTHESE.md, pdf.sh

- [FACT] No St Leger, St Ledger or Sallinger at Grove or in the parish: tithe registers (1820s-1830s), [Griffith's](https://www.failteromhat.com/griffiths/kilkenny/tullaghanbrogue.php) (about 1850), [1901 and 1911 censuses](https://nationalarchives.ie/collections/search-the-census/).
- [FACT] The name lives on in the south-east of the county, around Inistioge, about twenty kilometres away: "Salinger" in 1829, "St. Ledger" about 1850, then 8 "St Leger" and 31 "St Ledger" in 1901-1911.
- [FACT] Grove: 21 lines in Griffith's (not 18 as written the day before), 6 inhabitants in 1901, 11 in 1911.
- The summary and its PDF are updated.

> [!NOTE]
> [HYPOTHESIS] "Salinger" in 1829, where "St. Ledger" is read twenty years later, illustrates the pronunciation noted by Carrigan. [TO BE VERIFIED] No link established between these Inistioge families and the St Leger of Tullaghanbrogue. Archive.org blocked our requests that day: the Inistioge tithe registers remain to be finished.

## 2026-09-30

### The report "From Cromwell to France (1597-1746)"

New document · Files: outside the repository, on the Desktop: RECHERCHE ST LEGER / 1 - Les St Leger de Tullaghanbrogue (rapport).pdf

Report of 22 pages in answer to the message from Jean-Christophe de Saint Leger, completed the same evening with his corrections. What it puts forward:

- The family does not leave the region after Cromwell: in 1665, Patrick and George St Leger live in the town of Kilkenny.
- 1689: the Cuffes are ousted; three St Leger serve in the army of James II. In 1691, they are outlawed.
- The report classes as fact that a captain St Leger of Rothe's regiment was killed at Fontenoy on 11 May 1745 (O'Callaghan, 1870, p. 365). According to the family, this is Richard, John's nephew.
- According to the family: about 1695, Antoine (aged 11) and Mathieu, sons of John, arrive in France and serve in the Irish Brigades; Mathieu dies at Culloden in 1746. The line continues through Jean-Bertin, born at Lille in 1724, then in Paris.

> [!NOTE]
> This report is not in the repository. The France part (Antoine, Mathieu, Fontenoy) is taken up and sourced on 4 October in the exile folder; the rest (1665 at Kilkenny, the ousting of the Cuffes in 1689, the three St Leger of the army of James II) has not yet been cross-checked here. Two discrepancies with the folder: it dates the Down Survey map to 1655 (the cartouche says 1657) and cites a 1 m LiDAR from the Geological Survey, whereas no open LiDAR had been found on the point on 28 September. To be redone source by source.

## 2026-10-01

### The St Leger estate of 1607 drawn on the map

Discovery, Map · Files: HISTOIRE.md §4.7, data/domaine-1607.geojson, sources/bornage-1607-traduction.md, carte.html

Starting point: the French translation of the boundary description of the Thomastown inquisition (1607), a family typescript sent by Engue's father. Method: find the set of present-day townlands whose neighbours and junction points are those of the text. Three passes during the day:

1. First outline: 17 townlands.
2. The south-west fixed on Carrigan's English text: Foxcover and Greatoak come in; three junction points of the text (Kilbehe, Cowlishill, the Pallagh) are found again on the present boundaries.
3. Cross-check with the 1839 map and the civil parishes: Muck, in another barony, leaves the estate.

- Result: 19 townlands, 1,375 ha.
- [FACT] All are in the barony of Shillelogher: parish of Tullaghanbrogue (947 ha, that is Tullaghane and Lislonen) and parish of Killaloe (429 ha, that is Derrin), exactly as in the Down Survey.
- [FACT] The ford where the boundary description begins, "le Maddeduffe", is the present Black Stick Bridge, 8 m from the eastern boundary.

> [!NOTE]
> [HYPOTHESIS] The outline remains a reconstruction. It exceeds the Down Survey (1,375 ha against 1,206), mainly on the Killaloe side (429 ha against 291): were Greatwood and Deerpark (129 ha, Desart's wood and park) part of it? No place name from the boundary description (Tobernedoihy, Pallagh, etc.) is written on the 1839 map.

### The summary is enriched with the 1607 estate

Update · Files: SYNTHESE.md, domaine-1607.jpg, Grove-Tullaghanbrogue-St-Leger.pdf

- New section on the 1607 estate, with the map of the outline.

> [!NOTE]
> This is the PDF filed as no. 2 in the Desktop folder.

### The family coat of arms on the cover

New document · Files: blason.jpg, blason.svg, pdf.sh, README.md, carte.html; on the Desktop: Blason - propositions

- Arms "azure fretty argent, a chief or", drawn in several versions; the one retained is the engraving heightened in period colours.
- Placed on the cover of the PDF, at the head of the folder index and in the header of the map.

> [!NOTE]
> The link between Engue's family and the St Leger of Tullaghanbrogue rests on the family tradition and papers (the uncles' book: branch of John, sons Antoine and Mathieu in France about 1695). No public archive consulted proves it yet. Lead: the Service historique de la Défense, at Vincennes.

### The map without internet, and the Desktop folder

Map, Folder · Files: hors-ligne/, data/osm-fond.json; on the Desktop: RECHERCHE ST LEGER

- Offline map in a single file, with a built-in OpenStreetMap background (roads, paths, hedges, buildings, water, woods): it opens without a connection.
- "RECHERCHE ST LEGER" folder on the Desktop: 1, the report; 2, the summary; 3, the interactive map; 4, the offline map; the shortcut to the online map; the coat of arms proposals.

> [!NOTE]
> No offline satellite view: Esri's terms forbid it.

## 2026-10-02

### A note from the family "Bible": the 1713 mission

Lead · Files: EXIL.md

- Note from Engue's father citing page 340 of the family "Bible": in 1713, Torcy, minister of Louis XIV, entrusts a mission to "Laurent (Lawrence)", captain in Sheldon's regiment.
- Two searches launched in parallel: French sources, then Irish and Jacobite sources.

> [!NOTE]
> The note dated the letter to June and sent the agent to England: both points are corrected on 4 October, on reading the letters themselves.

## 2026-10-04

### The "Sellinger" mission to Hanover (1713) and the French branch

Discovery, Correction, New document · Files: EXIL.md, mission-sellinger/, HISTOIRE.md §4.6, SOURCES.md §6.7, README.md

Read in the *Calendar of the Stuart Papers* (vols. I and VI), each quotation re-read on the page image:

- [FACT] 24 July 1713, Berwick to James III: "I believe M. Tallon will employ M. Sellinger (St. Leger) in Mr. Horne's (Elector of Hanover's) country". Torcy sends a St Leger to the Elector of Hanover ([pages 270-271](https://archive.org/details/calendarofstuart01grea/page/n379/mode/2up)).
- [FACT] 31 August 1713: departure planned in four or five days, equipped by Torcy. After September 1713, no letter mentions it any more.
- [FACT] In the key to James III's cipher, "Selinger" has his own number: S 1.
- [FACT] 28 March 1714: the conversion demanded of James III blocks his restoration. Queen Anne dies on 1 August 1714 and the Elector of Hanover becomes King George I.
- [TO BE VERIFIED] Laurent de Saint-Leger (1659-1737), according to the family papers and the Pattou genealogy: Tyrconnell's cavalry, Irish Brigade, wounded at Ramillies in 1706, knight of Saint-Louis in 1729.
- [FACT] In 1905, Carrigan (p. 203) publishes the pedigree handed over by a Jean Maurice de St Leger, of Paris: it has Mathieu born at Kilkenny in 1695 and his son at Lille in 1724, and links itself to the St Leger of Ballyfinnan. Carrigan doubts it and leans towards the branch of Kilkenny town.
- An illustrated page on the mission (letters, portraits, cipher, map): in the folder and on [claude.ai](https://claude.ai/artifact/LU1gnDg8MtCvECm5n5q6h1).

> [!NOTE]
> [HYPOTHESIS] Is Laurent "M. Sellinger"? Very consistent, not proved: no letter gives his first name, rank or regiment. Trap: in these letters, "Laurence" is a code name for the Elector, not Laurent's first name. [TO BE VERIFIED] The link to Tullaghanbrogue carried by tradition remains to be reconciled with Ballyfinnan (1905) and the Kilkenny branch (Carrigan). Next step: Laurent's papers for 1712-1715, then his burial record at Mézières (1737) and the SHD.

### Opening of the chronological journal

Folder · Files: Journal Chronologique St Leger/, journal.sh, .githooks/pre-commit

- Each discovery, correction, new document or change to the map is now recorded here, dated, with its remark.
- The journal exists as a web page and as a PDF; a copy goes to the Desktop folder at each update.

> [!NOTE]
> The earlier entries were reconstructed on 4 October, from the folder's change history, the report of 30 September and the exile folder. From here on, each entry is written on the day itself.

### The family's service records, and two 1689 rolls that match them

New document, Discovery, Correction · Files: EXIL.md §2.1, §2.3, §3.0, §3.2-3.4, §5; sources/etats-de-service-famille.md

- [TO BE VERIFIED] Family document "St Leger : Brigades Irlandaises et Legion Irlandaise", sent by Engue's father: service records of Laurent, the two Johns, Richard, Antoine, Mathieu, Jean-Bertin, his brothers and his son Louis-Justin, and of the Mayo branch in the Irish Legion.
- [FACT] 1689 roll of Tyrconnell's cavalry: a "St. Leger" quartermaster, under Lieutenant-Colonel Sheldon. Roll of Richard Butler's regiment: a lieutenant "St. Leger" in Captain Archer's company (*Jacobite army in Ireland, 1689*, pp. 241 and 204; D'Alton, vol. II). The family places Laurent and John there.
- [FACT] Carrigan (vol. 3, p. 46) cites two Anthony St. Leger outlawed at Kilkenny in 1690-96, one of them an "Anthony St. Leger fitz George", on the same list as some Archers.
- [HYPOTHESIS] If John's father is this Anthony son of George, the chain George of Tullaghanbrogue → Anthony → John → Mathieu (born in 1695) has normal generation gaps, and Carrigan's objection to the 1905 pedigree falls.
- Settled: the captain killed at Fontenoy is Richard; Mathieu dies at Culloden; Jean-Bertin is a lieutenant on the French list and a captain on the English list.
- Correction: the result "no St Leger in D'Alton" came from an OCR error.

> [!NOTE]
> Two inconsistencies to put to the family: Antoine's date of birth (1683 according to the document, 1673 according to Pattou, whereas a younger son aged 11 in 1696 was born about 1685), and the order of Mathieu's sons (Richard, born in 1733, is said to be third; Guillaume, born in 1737, second). Best lead for archive proof: the proofs of nobility of Jean-Bertin and Louis-Justin, made on documents that came from Kilkenny.

### The 1607 estate: Cowlishill found, Ballykeefe ruled out, and a separate document

Discovery, Map, New document · Files: HISTOIRE.md §4.7, SYNTHESE.md, data/domaine-1607.geojson, domaine-1607/

- [FACT] Register of confiscations of the barony of Crannagh (BSD, folio 202, [image 493](https://www.downsurvey.ie/down-survey-of-ireland-data-prep/data/output/bsd/images/full/QRO_1_1_3_12_Page493.jpg)): the Countess of Ormond holds in 1641 "Ballykeife & Killballykeife, part of Tulloghan parish" (831 acres) and "Cooleshillmore in Killalooe parish" (234 acres). The map of Crannagh sent by Engue's father writes "Coolechill more".
- [HYPOTHESIS] "Cowlishill" in the boundary description = Cooleshillmore = the present townlands of Cooleeshal and Ballykeefe Bog. Two western boundary points then fall into place on the map, and the "Aghsowllyn" anomaly noted on 1 October disappears.
- [HYPOTHESIS NOT RETAINED] An encroachment of the estate onto Ballykeefe: the present townlands of the Ballykeefe group measure 528 ha, as much as Ormond's land of 1641 (545 ha), and the 1607 text names Ballikife as a neighbour.
- [FACT] The area gap with the Down Survey (about 258 acres too many on the map) lies almost entirely in Greatwood and Deerpark; the other parts come within 4% or less.
- New document "Domaine St Leger de 1607, carte et méthode" (3 pages), copied into the Desktop folder; online map and offline map updated.

> [!NOTE]
> It remains to be known whether Greatwood and Deerpark, Desart's wood and park, belonged to the St Leger in 1641. The exact line of the north-west (the Dromyne, the wood of Muck) remains unknown to within a few hundred metres.

## 2026-10-05

### The family's answers, the 1783 confirmation and a pension for the widow of a Culloden officer

Discovery, Update, New document, Folder · Files: EXIL.md §3.0, §3.5, §5

- [TO BE VERIFIED] According to the family, George has two sons, Patrick and Anthony, both married to Archers. Anthony is John's father, John is the father of Antoine and Mathieu: Carrigan's "Anthony fitz George" is indeed this link. Laurent is a son of Patrick, first cousin of John.
- [TO BE VERIFIED] "Bible", pp. 384-387, transcription of the Council's decree of 21 June 1783 which maintains Jean-Bertin in his nobility: "five degrees of continuous descent" back to "Geoffroi (read George)", an ancestor who was living in 1641. That makes exactly Jean-Bertin, Mathieu, John, Anthony, George.
- [FACT] SHD document (photo by Philippe Florentin): in 1748, Prince Charles Edward asks for "150 à la veuve du S<sup>r</sup> de S<sup>t</sup> Leger ci-devant lieutenant dans la Brigade de Bulkeley qui a servi 30 ans et est mort des blessures qu'il a reçues à la bataille de Culloden" (150 for the widow of Sieur de St Leger, formerly lieutenant in Bulkeley's Brigade, who served 30 years and died of the wounds he received at the battle of Culloden). [STRONG HYPOTHESIS] This is Mathieu.
- Settled: Antoine was born in 1683 (his will); Richard (1733) is Mathieu's second son, Guillaume (1737) the third.
- Shelfmarks to check at the BnF: Chérin 183, file 3664, and Nouveau d'Hozier 206.
- New folder "Pièces jointes" on the Desktop: the attachments of the emails exchanged since September, and the registers and scans consulted during the research.

> [!NOTE]
> The rank does not match: "lieutenant" in the SHD document, "captain of artillery" in the Melfort certificate. The "Bible" transcribes the 1783 decree without reproducing it: the original is to be sought at the Archives nationales. The SHD photo is low resolution, and a better shot would give the date and the shelfmark.

### The BnF Saint-Leger file: the 1777 documents, read online

Discovery, New document · Files: EXIL.md §3.5, §3.6

- [FACT] The shelfmark given by the family is right: BnF, Chérin 183, file 3664, digitised on [Gallica](https://gallica.bnf.fr/ark:/12148/btv1b10081108f/f183.item). Chérin summarises there the six documents of Jean-Bertin: the attestation of the mayor of Kilkenny (24 January 1777), Molloy's genealogy (27 January 1777), the Melfort certificate (1781), the certificate of the Irish College on Mathieu's birth (22 May 1695) and two baptism extracts at Saint-Omer.
- [FACT] The 1777 documents make Mathieu descend from Geoffroy St Leger "of Newtown" and Hélène Knaresborough, through Antoine (and Cécile Archer) then Jean (and Honora Leigh). Molloy adds that this Geoffroy lost his property after 1641, given to a Cuffe whose great-grandson was made Baron Desart in 1733.
- [HYPOTHESIS] This fate is that of George of Tullaghanbrogue (register of 1653): Molloy would have merged two men under one name. The generations also lean towards George.
- [FACT] Louis-Justin in the Léonore database (LH/2437/64): born on 6 August 1772 at Saint-Omer, godfather his uncle Guillaume-Joseph; member of the Legion of Honour in 1804 as a captain of engineers.
- The second shelfmark (Nouveau d'Hozier 206) contains no Saint-Leger file.

> [!NOTE]
> Neither the 1777 attestation nor the genealogy names George or Tullaghanbrogue: the correction "read George" comes from the "Bible". Next leads: the decree of 21 June 1783 at the Archives nationales (series E), and Louis-Justin's pupil file (Archives nationales, fonds of the École royale militaire).

## 2026-10-06

### St Leger and Sallinger gravestones at Burnchurch (18th century)

Discovery, New document · Files: HISTOIRE.md §4.6, EXIL.md §3.6

- [FACT] Photos by Bernie Kirwan, Burnchurch graveyard: "Patrick St Leger", who died on 27 February 17[70] aged 65, and his wife "Mary St Leger alias Nowlan", who died on 3 June 1826 aged 99, stone erected by their son John; beside it, "Edm[un]d Sallinger", who died on 2 February 1771 aged 70, stone erected by his nephew Timothy Martin.
- [NEGATIVE FACT] Carrigan (1905) does not record these stones; at Burnchurch, he gives only the tombs of the Fitzgeralds, including that of Anastatia St. Leger, wife of Roland Fitzgerald (16th century).
- [FACT] Carrigan p. 202: a Geoffrey of Newtown is outlawed on 21 April 1691 with his son James, the same day as Geoffrey "of Desart" and Patrick "of Tullaghene" (p. 388). So there are indeed two Geoffreys.
- [HYPOTHESIS] Patrick and Edmund, born about 1701-1705, may be brothers. They are St Leger who stayed Catholic and modest beside their former lands; their branch is not established.

> [!NOTE]
> The "Patrick Sallinger" cited by Carrigan about 1908-1911 cannot be the one of 1770. Leads: Catholic registers of Danesfort, Tithe Applotment Books and Griffith's Valuation for Burnchurch.

### The research is now also available in English

New document, Map, Folder · Files: en/, journal.sh, pdf.sh, deploy.sh

- Translated into English: the report "From Cromwell to France (1597-1746)", the summary, the document on the 1607 estate (with its map) and this journal. The two diagrams of the report (timeline and tree of the two branches) have been redrawn in English.
- The map exists in English, online ([English version](https://carte-grove-production.up.railway.app/en/)) and offline; a button switches between the two languages.
- Everything is on the Desktop, in "English version".

> [!NOTE]
> Every new finding will need to be recorded in both languages. Quotations from English sources (Carrigan, registers) are given in their original English, not translated back.

### The Latin text of the 1607 inquisition, and Bunbury's article on the Cuffes

Discovery, Correction · Files: HISTOIRE.md §4.3, §5.2; sources/bornage-1607-traduction.md

- [FACT] The original of the Thomastown inquisition is located: *Inquisitionum Repertorium* I (1826), Kilkenny, James I, no. 2, "Ib' 5 Sept' an' 5", [scan view 153](https://archive.org/details/india.history.resource.77918/page/n153/mode/1up). Edmund's property at the bottom of the left column, the Latin bounds at the top of the right column.
- [FACT] The same inquisition names "Patric' Sentleger de Kilken'", who holds two crofts from Edmund (place left blank in the edition, see the correction of 7 October) ("Oliver's croft", "James his croft"): the city branch, already tied to the head of Tullaghanbroge in 1607.
- [FACT] Turtle Bunbury's article (2002), archived copy sent by Engue's father: Joseph Cuffe elected MP for Knocktopher in 1665 and unseated on petition; confirmed in 1678 in possession of Castleinch; 420 acres "in Killaloe"; Agmondesham mayor of Kilkenny from June to December 1687, then MP in 1695-1699 despite an inquiry into fabricated voters.
- Correction: Bunbury inverts the two names of the 1666 patent; Carrigan gives Tullaghane = Cuffe's grove and Lislonen = Cuffe's Desert.

> [!NOTE]
> The article names no St Leger. It settles two family recollections: the seat lost on petition was a seat in Parliament (Knocktopher), not a mayoralty, and the "1678 confirmation" concerns Castleinch.

### The English version brought up to date

Update · Files: en/RAPPORT-1597-1746.en.md, en/SYNTHESE.en.md, en/journal.en.md, SYNTHESE.md

- The English report now includes Bunbury's article: Joseph Cuffe MP for Knocktopher in 1665, confirmed at Castleinch in 1678, Agmondesham mayor in 1687. The question "Cuffe mayor of Kilkenny in 1678" is closed.
- Both summaries (French and English) link directly to the page of the 1607 inquisition in the *Repertorium*.

> [!NOTE]
> The French report "Les St. Leger de Tullaghanbrogue" (Claude document) still has the old version on the Cuffes: to be aligned with the English report.

## 2026-10-07

### The family's feedback on the 1607 inquisition: Patrick, Callan and Lyslonen

Correction, Discovery, Lead · Files: HISTOIRE.md §4.3, §4.6

- Correction: the 1826 edition leaves **blank** the place of the two crofts that Patrick St Leger "de Kilken'" holds from Edmund. The reading of 6 October wrongly placed them "in Kilkenny"; the uncles place them in Callan, which the surrounding text makes plausible. [TO BE VERIFIED]
- [TO BE VERIFIED] For the family, this Patrick is a brother of George, a rich merchant (10 hearths in 1665), who died without issue in 1671, widow Mary Wading. [HYPOTHESIS] As George was born around 1603, the Patrick holding land in 1607 may rather be Carrigan's "Patrick St. Leger, who died in 1607-8", root of the city branch.
- [FACT] The 1626 inquisition (*Repertorium* I, no. 11, [view 165](https://archive.org/details/india.history.resource.77918/page/n165/mode/1up)): Edmund's lands and rents, trust deed of 20 July 1621 (including "Wil' Sweetman de Castleife"), death on 10 October 1625, George heir, widow "Eliz'". The printed summary names neither Callan nor a castle at Callan, which come from the 1641 list.
- [FACT] A St Leger is called "of Dizart" in 1691, while the Cuffes live at Castleinch then Burnchurch: a partial answer to "who lived at Lyslonen?".
- Lead: "Notes on Kilkenny woods and nurserymen", *Old Kilkenny Review* no. 22 (1970), pp. 17-23, on the woods (Greatwood).

> [!NOTE]
> The uncles' description of the castle of Lyslonen ("Bible", p. 304) probably comes from the Down Survey barony map (BnF, "Anglais 1"), the only Petty map known for Shillelogher: a gabled building and a square tower at "Lislonenn". To be compared with the uncles' text.

### Report for Engue's father: "Back to the 1607 inquisition"

New document, Correction · Files: notes/2026-10-07-retour-inquisition-1607.md, notes/Retour-inquisition-1607.pdf, HISTOIRE.md §4.3

- A 5-page report for Engue's father, with extracts from the 1826 page (1607: Edmund, Callan, Patrick; 1626: the trust with William Sweetman), and three questions for him.
- Correction: in 1626 the manor counts 13½ great-measure acres (the OCR read 131), checked on the image.

> [!NOTE]
> Desktop copy: "7 - Retour sur l'inquisition de 1607 (7 octobre).pdf" (French only).

### The journal becomes easier to read

Update · Files: journal.sh

- On the web page, each entry fits on one line (title and type); a click opens it. The most recent entries are at the top, with a button to reverse the order.
- A search bar (a name, a place, a year) shows only the entries that mention it and highlights the word; buttons filter by type (Discovery, Correction, Lead…).
- The PDF opens with a one-page table of contents, then the entries in chronological order. Technical file names no longer appear.

> [!NOTE]
> The content has not changed, only the presentation: each entry keeps its note.


### The name is spelt Saint Leger, without an accent

Correction · Files: blason.svg, blason.jpg, carte.html, EXIL.md, README.md, mission-sellinger/index.html

- The family name is spelt "Saint Leger" or "de Saint Leger", without an accent, at Engue's request. Corrected on the coat of arms ("DE SAINT LEGER"), on the covers of the PDFs, on the maps, in both journals and in the texts of the research, in French and in English.
- Titles of sources and archive references stay as they are written, with the accent where there is one: Pattou, "Famille(s) de Saint-Léger", and the transcriptions of the family's service record document.

> [!NOTE]
> Eighteenth-century French archives write the name in several ways ("St Leger", "Saint-Léger"). When searching catalogues, try both spellings.

### The open leads, taken one by one: Patrick, the Sweetmans, 1691, Seton, the Petty map

Discovery, Correction, Lead · Files: HISTOIRE.md §4.3, §4.6; EXIL.md §3.3, §5; sources/petty-1657/

- [FACT] Patrick St Leger, clerk of the Crown for the county, son of James of Ballyfinnan, died on 21 February 1608, husband of Margaret Shee (Carrigan, vol. 3, p. 202). [HYPOTHESIS, strong] He is the "Patric' Sentleger de Kilken'" holding from Edmund in 1607, not a brother of George.
- [FACT] Kilkenny hearth roll, 1665 (Fewer, OKR 2001, read): George (4 hearths, Hightowne Ward), Patrick (10, North Ward), Anthony (2, The Butts), William (1, Kilcreen). No will and no Mary Wading in Carrigan, Vicars or Phillimore.
- [FACT] The William Sweetman of 1621 is the one of Castle Eve, near Callan. On the slab of John Sweetman of Castle Eve (d. 1605), the impaled shield bears "the fretty of the St. Legers" (Carrigan, vol. 3, p. 328): a sign of an alliance, still to interpret.
- [FACT] Full list of the 1690-1696 outlaws (Carrigan, vol. 4, app. V, p. 403): Geoffry "of Dizart", Patrick "of Tullaghene", Anthony of the city, Geoffry and James of Newtown (21 April 1691), Anthony fitz George (6 November 1696).
- [FACT] Jean-Bertin in Seton and Arnot, *The Prisoners of the '45* (vol. III, no. 2954): captain in the Royal Scots, Inverness then the Marshalsea, discharged.
- [FACT] Petty map (1657) at full resolution: at Lislonenn, a gabled house and a crenellated tower; at Tullohaue, a church and a rectangular building without battlements.
- [FACT] Eileen McCracken's article on the woods (OKR 1970) read: the Desart oak wood in the 18th century, nothing on the St Legers.
- Negative: no "Desart" collection at the NLI; the Cuffe papers (Grattan Bellew, MS 49,674) have no detailed lease before 1701.

> [!NOTE]
> Still offline: the 1783 decree and Louis-Justin's proofs (Archives nationales, Geoffray's repertory), the list of French officers of 1746 (British Library, Add. MS 29674), Carrigan's extracts (St Kieran's College) for Patrick and Mary Wading, and the date of 20 or 21 April 1691 (Harleian MS 7545).

## 2026-10-09

### Second wave of research: the Sweetmans, the Tudor fiants, Glasgow, Kilkenny 1660-1700

Discovery, Correction · Files: HISTOIRE.md §4.3, §4.6; EXIL.md §3.3

- [FACT] Deed of 20 April 1604 (1638 inquisition on John Sweetman, baron of Erley): he conveys Erley and Castle Eve to "Edm' St. Leager" and three others. In 1621 William Sweetman is in turn a trustee for Edmund: the trust runs both ways.
- Correction: the Newtown Erley slab is that of John Sweetman and Ellen Fanning; the St Leger fretty is in the wife's half, itself divided. [HYPOTHESIS] It comes through the Fanning family, not a direct Sweetman–St Leger marriage.
- [FACT] Tudor fiants: Patrick St Leger of Tullaghanbroge pardoned in 1549, his wife Johanna Grace (1553), Edmund fitz Patrick (c. 1574), Oliver (1584), his sons Edmund, Thomas and Robert (1602), William "of Dirintoake" (1602-1603).
- [FACT] Glasgow Jacobite officers database: "ST LEGER, Mathieu. Captain, Artillery, Picquets. K, Culloden" (source: *No Quarter Given*, 2001). The first public source, outside the family papers, for Mathieu's death at Culloden.
- [FACT] Carrigan's appendix V re-read: Patrick "of Tullaghene" outlawed on 21 April 1691. Will of Lewis Bryan (proved 1671): "John St. Leger and Luke Archer" his nephews. "Michael St. Leger" admitted under the Articles of Limerick (Simms).

> [!NOTE]
> The father's answers ("Retour no. 3", 1611, 1639) are handled in parallel by the "Journal Chronologique" session. Point to explain to him: the printed edition does read 13½ great-measure acres (not 131), i.e. about 1,200 to 1,600 ordinary acres for Tullaghanbroge.

### Report for Engue's father: "The leads taken one by one"

New document · Files: notes/2026-10-09-pistes-reprises.md, notes/Pistes-reprises-9-octobre.pdf

- A 6-page report answering "Retour no. 3": the 13½ acres (1626 extract), Patrick of 1607, Patrick and Anthony in 1665, the 1621 deed, the Sweetmans (1604, slab corrected), the Petty map, Mathieu at Culloden (Glasgow, Seton), and three questions.

> [!NOTE]
> Desktop copy: "8 - Les pistes reprises une à une (9 octobre).pdf" (French only). The 1611, Kilseline and 1639 points will get a separate answer.

### The second report completed with the Lodge deeds

Update · Files: notes/2026-10-09-pistes-reprises.md, HISTOIRE.md §4.3

- [FACT] Patent of 17 December 1607 (Lodge/2/205): "13 A. & ½ of great Country measure", a second confirmation of the 13½ acres. Deed of 20 July 1621: an enfeoffment to uses, not a will (Lodge/18/2769). "House & Castle on the south side of Callan" in the grant of 29 March 1639 (Lodge/6/268). Found by the "Journal Chronologique" session.

> [!NOTE]
> Report no. 8 on the Desktop is replaced by this completed version.

### The royal grants of 1607 and 1639, and the 1611 exchange with Ormond

Discovery, Correction, Lead · Files: sources/lodge-patentes-1607-1639.md, HISTOIRE.md §4.7, SOURCES.md

- [FACT] Grant to George of 29 March 1639 (NAI, John Lodge manuscripts, Lodge/6/268), found by Engue's father and read in full resolution on the [Virtual Record Treasury](https://virtualtreasury.ie/item/NAI-Lodge-6-268): the manor of Tullaghanbroge is created with its courts and free warren, "A House & Castle on the south side of Callan", and Killtullaghmaine appears. Date corrected: "10 April 1639" closes the previous entry.
- [FACT] Grant to Edmund of 17 December 1607 (Lodge/2/205), after he surrendered his lands on the 9th: the full bounds in English, 30 acres great measure, and rents and grazing rights outside the estate, including Pontraght (Coontraght), "parcell of Ballimacka". This is the "1608 patent" of the family papers.
- [FACT] 1611: two fines between Edmund and the Earl of Ormond, on 14 April, held at the NLI ([D. 3487](https://catalogue.nli.ie/Record/MS_UR_054404), Carlow; [D. 3488](https://catalogue.nli.ie/Record/MS_UR_054405), "Derrynestocke, etc."), not digitised.
- [FACT] The Down Survey database gives George 16 townlands in 1641, including Coontraght, Ballybur and Muck Meadows, outside our outline.
- "Kilseline": it is "Kibshelane" (Kilsheelan, Tipperary), in the next entry, a grant to Richard Butler.

> [!NOTE]
> [HYPOTHESIS] One acre great measure is worth about 40 ha (99 English acres), from the 30 acres of 1607 and the 1,840 acres of the Down Survey. Cowlishill still belongs to Ormond in 1641: the map does not change. To know what the 1611 fines transferred, a copy must be ordered from the NLI.

### Report to the father: "The deeds of 1607, 1611 and 1639"

New document · Files: notes/2026-10-09-actes-1607-1611-1639.md, notes/Actes-1607-1611-1639.pdf, notes/img/

- A separate 6-page reply to his emails of 9 October: the 1639 grant read in full (date corrected to 29 March), Edmund's 1607 patent (bounds, Cowlishill a neighbour, rent from Pontraght), the 1611 fines at the NLI, "Kilseline" (Kibshelane, Tipperary) and the areas from his map (1,594 + 246 acres, about 40 ha per acre great measure). Three questions for him.
- Attachments from his three emails filed in "Pièces jointes / Mails avec Papa / 2026-10-09 …"; full pages of the Lodge deeds in "Sources consultées pour la recherche".

> [!NOTE]
> Desktop copy: "9 - Les actes de 1607, 1611 et 1639 (9 octobre).pdf" (French only). Reply sent to the father on 9 October at 6:18 pm, with reports no. 8 and no. 9 attached, with Engue's approval.

## 2026-10-12

### The father's replies of 11 and 12 October: the 1611 fines, Mooretown, Boly, the 1621 deed

Lead · Files: HISTOIRE.md §4.7, EXIL.md §3.0, sources/lodge-patentes-1607-1639.md §5

- [FACT] The uncles' transcription ("Bible", pp. 305-306) of the two fines of 14 April 1611: it is an exchange. Edmund gives up to the Earl of Ormond and his trustees Loghill, Ballyosker, Castellmarrig and Rosseconnell (6,300 acres); the Earl gives up to him his rights over 360 acres "at Dyrrintoicke, the two Ballynemonies and Mooretown". Each party pays a hundred marks.
- [TO BE VERIFIED] The uncles' notes: Mooretown would be Cooleshill; the land left blank in 1607 for Patrick's crofts would be Boly ("Patrick Saint Leger of Boly", 1617); Elizabeth, Edmund's wife, would be a daughter of George Sweetman, executed in 1583 (after O'Hart).
- [TO BE VERIFIED] According to the father, the deed of 20 July 1621 is George's marriage settlement with "Megge" (Margaret) Rothe, and Kilseline appears in it. Jean-Bertin reached Scotland as a lieutenant and Charles Edward made him a captain on the spot.
- The father approves the copy request to the NLI (11 October), drops the parcel overlay and asks for four searches: Petty's "Terriers", Mooretown and Kilseline, the "Ossory Administration Bonds", the 1783 decree.

> [!NOTE]
> Attachments from his emails (annotated reports no. 8 and no. 9, the Crannagh map, photos of the Bible) to be filed on the Mac in "Pièces jointes / Mails avec Papa". The photos of the 1621 deed arrived only as thumbnails: full-size copies requested.

### The Ballicallan and Tullohan terrier, and the symbols on Petty's maps

Discovery, Correction · Files: HISTOIRE.md §5.1, §7.3, SOURCES.md §2.1, notes/img/

- [FACT] The Down Survey server still holds, outside its menu, the parish maps and terriers (1786 copies, NLI). For Crannagh: "The Parrish of Ballicallan part of Tullohan and part of Killalooe Parrishes lyeing together", surveyed in 1655 ([terrier](https://www.downsurvey.ie/down-survey-of-ireland-data-prep/data/output/maps/04-Terrier/Kilkenny/Cranagh/Ballicallan%20and%20Tullohan%20t/ImageProperties.xml)).
- [FACT] Rows E and F: the Countess of Ormond holds "Ballikeife and Kilballikeife" (831 acres) and "Cooleshilmoore in the Parrish of Killaloe" (234 acres), as in the BSD (folio 202). "A very Spacious House at Ballykeife": on the map, a crenellated tower inside a large hatched enclosure (a *bawn*).
- [FACT] Nine Crannagh maps compared with their terriers: a cross on a gable marks a church, a crenellated tower a castle, a small gabled rectangle a house. No castle is called "ruinous". [HYPOTHESIS] The drawing does not show a building's condition: the unbattlemented rectangle at Tullohane does not mean "in ruins".
- Correction: the file said "no terrier for Shillelogher". [FACT] (from the catalogue entry) It exists but is not online: Draper's terrier (1657), with "Tullahane" and "Killalow", British Library, Add MS 72872, ff. 17-22, not digitised.

> [!NOTE]
> The parcel overlay is dropped, at the father's request. Caveat: the Crannagh maps are by the Greenes and Dalton, the Shillelogher map by Draper; their conventions may differ.

### Mooretown and Kilseline not found; Kilsheelan withdrawn

Correction · Files: HISTOIRE.md §4.7, sources/lodge-patentes-1607-1639.md §4

- [NEGATIVE FACT] No Mooretown in Co. Kilkenny: not among the 3,072 townlands, nor the county's 1,535 townlands in the Down Survey database, nor in the 1826 *Repertorium*. Cooleshillmore (today Cooleeshal) belongs to the Ormonds in 1641 and 1670; Cooleshillbeg, 14 km to the north (Odagh parish), is a namesake.
- [HYPOTHESIS] Mooretown comes from a reading of "Coolechill more", or from the "magna mora" of the 1607 bounds (Ballykeefe Bog), or stands for Killtullaghmaine, which holds the same place in the 1639 list.
- Correction of the 9 October entry: "Kilseline" is not "Kibshelane" (Kilsheelan, Tipperary). According to the father, it appears in the 1621 deed. [NEGATIVE FACT] No Kilseline, Kilsellan or Kilshelan in Co. Kilkenny (townlands, Down Survey, *Repertorium*, Carrigan).

> [!NOTE]
> logainm.ie (CAPTCHA) was not consulted. Only the copy of fine D. 3488 and the text of the 1621 deed will settle it.

### The Odogh lands (1317-1550) and a second Patrick, in the NLI "Sources" database

Discovery, Lead · Files: HISTOIRE.md §4.3, §4.5, §4.7, SOURCES.md §6.8

- [FACT] The four manors given up in 1611 are St Leger lands in Odogh, in the north of the county: Rosconyll in 1317, "Leauvghyll, Balyesk, Castellemarge" in 1333, "the manor of Lewghill, Ballioskill" in 1428, leases from 1500 to 1537, a lawsuit of 1550 with Sir Bryan FitzPatrick "as to lands in Rosconell, Lawghyll and Ballyosker, Co. Kilkenny" ([search "Sentleger"](https://sources.nli.ie/Search/Results?lookfor=Sentleger&type=AllFields)).
- [STRONG HYPOTHESIS] The "Leawghill, Hackettstown, Co. Carlow" of fine D. 3487 is a catalogue error: it is this Loughill in Kilkenny.
- [FACT] A Patrick St Leger takes an oath as an officer of Ormond on 13 August 1608; a "P. St. Leger" receives a fine from Ormond on 20 November 1615; on 18 August 1623 (*Repertorium*, Kilkenny, James I, no. 41), a Patrick St Leger is a trustee of the baron of Burnchurch for lands including "Bwolye" (Booley). [HYPOTHESIS] Since Patrick the clerk of the Crown died on 21 February 1608 (Carrigan), this is a second Patrick, an adult by 1608.
- [FACT] (from the catalogue entry) Lead: "St. Leger - Comerford tomb at Grove, near Grange, Co. Kilkenny", *Old Kilkenny Review* no. 21 (1969), pp. 86-88.

> [!NOTE]
> The database's detailed records are protected against robots: their text was read in the results pages. The 1623 entry needs re-reading on the *Repertorium* image. The 1969 article remains to be read (Kilkenny Archaeological Society website down that day).

### The "Ossory Administration Bonds" and the decree of 21 June 1783

Lead · Files: SOURCES.md §6.7, §6.8, EXIL.md §5

- [FACT] The Ossory bonds burned in 1922; the 1660-1857 index survived (microfilm at the NLI and NAI). Partial transcription: Hilary Walsh, "Ossory and Leighlin Administration Bonds", *The Irish Genealogist*, vol. 4, no. 5 (1972), pp. 477-489. [HYPOTHESIS] This is the uncles' source.
- [NEGATIVE FACT] (limited to what is online) Neither Anthony († 1667), nor Patrick († 1671), nor Lucia Langton, nor Mary Wading. Carrigan saw the bonds before 1922; his notebooks are at St Kieran's College.
- [FACT] At the Archives nationales, the War department's decrees for 1783 are described only for July-December (E 2597). Louis-Justin's probate inventory (28 April 1851) is in the Minutier central, MC/ET/LII/913.
- Correction: Geoffray's index (1894) is online on [Gallica](https://gallica.bnf.fr/ark:/12148/bpt6k104830s), blocked from a cloud session. [HYPOTHESIS] The "Saint-Léger (Saint-Omer), 1787" of La Roque and Barthélemy (1867) is Maurice.

> [!NOTE]
> Nothing that matters is online: the 1970-1972 articles, Carrigan's notebooks and the June 1783 volume all go through written requests (report no. 10).

### Report to the father: "Terriers, Mooretown, Ossory and 1783", and six copy requests

New document · Files: notes/2026-10-12-rapport-10.md, notes/Rapport-10-Terriers-Mooretown-Ossory-1783.pdf, notes/2026-10-12-demandes-copies.md, notes/pdf.sh

- Report no. 10, illustrated with extracts from the Ballicallan terrier and map: the "Terriers" and their symbols, the two 1611 fines, Mooretown, Boly and the second Patrick, Sweetman and the 1621 deed, the Ossory bonds, the 1783 decree, the St Leger–Comerford tomb at Grove. Three questions for the father: full-size photos of the 1621 deed, the source for the St Legers' return to Killaloe, the scope of the British Library order (ff. 17-22, or only 17 and 20 to 22).
- Six requests drafted, in English for Ireland and London, in French for Paris: NLI (fines D. 3487 and D. 3488, with the note on Loughill), British Library (Add MS 72872, ff. 17-22), St Kieran's College through Bernie Kirwan (Carrigan's notebooks), IGRS (*The Irish Genealogist*, 1970-1972), National Archives of Ireland (Ossory bonds index, the "40 RC 5/4" transcript of the 1621 deed), Archives nationales in Paris (MC/ET/LII/913, and the January-June 1783 volume).
- New script `notes/pdf.sh`: lays out a report to the father, on the Mac and in a cloud session alike.

> [!NOTE]
> Nothing has been sent: neither the report nor the requests, which await Engue's approval (the NLI request is already approved by the father). Addresses marked [TO BE VERIFIED] to be confirmed before sending. On the Mac: copy the report to the Desktop as "10 - Terriers, Mooretown, Ossory et 1783 (12 octobre).pdf" (French only) and rerun ./journal.sh for the journal PDF.

### Oliver's tomb at Grove, restored by a "Baron St Leger of Tallaghan" around 1968; the 1623 inquisition re-read

Discovery · Files: HISTOIRE.md §4.3, §4.5, SITES.md (KK023-030003), EXIL.md §4, SOURCES.md §6.8, sources/inquisition-burnchurch-1623-repertorium-p162.jpg, notes/2026-10-12-rapport-10.md

- [FACT] Margaret M. Phelan, "St. Leger-Comerford Tomb at Grove, near Grange, Co. Kilkenny", *Old Kilkenny Review* no. 21 (1969), pp. 86-88 ([PDF](https://kilkennyarchaeologicalsociety.ie/wp-content/uploads/2021/05/OKR1969-87-Margaret-M-Phelan-St-Leger-Comerford-Tomb-at-Grove-near-Grange-Co-Kilkenny.pdf)): the tomb of Oliver St Leger and Ellen Comerford (1597; the print says "1957") bears the Passion on its south side and the St Leger fretty on its west side (drawings by Mai McElroy, 1968).
- [FACT] It "was recently restored and cleaned by the Baron St Leger of Tallaghan who is now the representative of the family living in Paris, and a member of the Kilkenny Archaeological Society". [HYPOTHESIS] A member of Engue's family: question put to the father.
- [FACT] Other tombs cited: Anastatia St Leger and Rowland FitzGerald at Burnchurch (1544); Richard Comerford and Joanna St Leger at Kilree (1622). [TO BE VERIFIED] The article then reverses the names (Ballintee cross, Carrigan vol. 4, p. 40).
- [FACT] Inquisition of 18 August 1623 re-read on the image ([view 162](https://archive.org/details/india.history.resource.77918/page/n162/mode/1up)): Patrick St Leger is jointly seised with the baron of Burnchurch of a castle, two mills and lands including "Bwolye al' Liffirgill"; all is conveyed by a fine to Michael Cowley and Peter Roth, Edmund's trustees in 1621.

> [!NOTE]
> Report no. 10 is completed accordingly (9 pages, four questions for the father). The 1623 inquisition does not date the seisin: Patrick is named in 1623, he may have acted earlier.

## 2026-10-30

### The map opens Petty's map directly, and the Ballicallan parish map

Map, Correction · Files: carte.html, en/carte-ui-en.json, en/carte-en.html, hors-ligne/carte-hors-ligne.html, en/carte-offline-en.html, HISTOIRE.md §5.1, SOURCES.md §2.1, CLAUDE.md

- The father's request (message of 30 October): the link to Petty's map led to the Down Survey home page, and finding the right map took a long time.
- [FACT] The site accepts a direct link: `?c=Kilkenny&bm=Sheelogher` opens the map of the barony of Shillelogher without a single click (checked in a browser). Under "Old maps", the link is now called "Petty's map (Down Survey), 1657" and goes straight there.
- New link just below: the parish map of Ballicallan and Tullohan (1655, 1786 copy), with its terrier, where Ballykeefe and Cooleshill belong to the Countess of Ormond in 1641.
- Correction of the 12 October entry: the parish maps and terriers are not missing from the site's menu; they open when the parish is chosen in the "Parish" list.
- English and offline versions rebuilt. The father also asks for the documents in English for Leslie: they have existed since 6 October (en/), and are sent to Engue.

> [!NOTE]
> Publishing is done from the Mac (./deploy.sh): the cloud session has no Railway. Then copy the offline maps to the Desktop again ("Cartes" and "English version").

## 2026-11-13

### 1691-1696: no trace of a St Leger rapparee, but an Ensign St Leger arrested in Kilkenny in 1692

Discovery, Correction, Lead · Files: EXIL.md §3.7, SOURCES.md §6.9, notes/img/2026-11-13-cspd-1693-kilkenny.jpg

- The father's question (email and messages of 12 November): James and Michael of Newtown, Patrick and Geoffrey, Anthony and John vanish between 1691 and 1695. Were they rapparees, killed without trial? He sends Simms's article (1961), a Google AI answer and Cosgrave's book (1747).
- [FACT] Viscount Sydney's letter of 23 January 1693 (*Calendar of State Papers Domestic*, 1693, pp. 15-17) names neither Patrick nor Geoffrey: for Kilkenny it lists an "Ensign St. Leger" among seven Catholic officers arrested in December 1692 for fear of a French landing, then released on security.
- [FACT] Anthony of the city of Kilkenny has two outlawry entries (21 April 1691, 6 November 1696), not five; Michael and John are not outlawed. Michael is admitted to the benefit of the Treaty of Limerick (Simms, p. 19).
- [NEGATIVE FACT] No St Leger rapparee, proclaimed tory, killed or executed in the State Papers of 1689 to 1697, the Ormonde manuscripts, Carrigan, the *Old Kilkenny Review* (1947-2016), Steele's catalogue of proclamations or Cosgrave.
- [FACT] The Irish act of 1695 against tories and rapparees: a proclaimed tory who does not surrender is convicted of high treason, and up to £20 goes to whoever takes or kills him. An "Antony St. Leger", a London highwayman in 1690, is an unrelated namesake.

> [!NOTE]
> The family's hypothesis is not refuted, but nothing supports it: archival silence is expected for dispossessed Catholics. Leads: *Analecta Hibernica* no. 22 (Simms's lists, 1960), the original list at Kew (SP 63/355), the Chichester House claims, Murtagh 2026, and the family sources for the 1691 and 1695 dates.

### Report to the father: "Outlaws, rapparees and disappearances"

New document · Files: notes/2026-11-13-rapport-11.md, notes/Rapport-11-Proscrits-rapparees-1691-1696.pdf, notes/img/

- Report no. 11, 6 pages: Simms's document (it is chapter 12 of *War and Politics in Ireland*), person by person from James to John, what the sources say about rapparees and the 1695 act, where proof could be found, how to read Simms's book (no free copy online; Google Books, inter-library loan), Cosgrave's book. Four questions for the father about his sources for the 1691 to 1695 dates.

> [!NOTE]
> Nothing has been sent. On the Mac: copy the report to the Desktop as "11 - Proscrits, rapparees et disparitions (13 novembre).pdf" (French only) and rerun ./journal.sh for the journal PDF.

### Second search on 1689-1703: the 1687 charter, Robert of Newtown in 1729, and Murtagh's book postponed to 2027

Discovery, Update, Lead · Files: EXIL.md §3.7, SOURCES.md §6.9, notes/2026-11-13-rapport-11.md, notes/Rapport-11-Proscrits-rapparees-1691-1696.pdf, notes/2026-11-13-demande-murtagh.md

- At Engue's request, a second, wider search: Williamite forfeitures, the Jacobite registers of Saint-Germain-en-Laye, the Stuart Papers, the *London Gazette*, the Treasury books and papers, the catalogues of Kew and the Virtual Record Treasury, the Irish Registry of Deeds.
- [FACT] James II's charter for Kilkenny (1687): "James St. Leger, merch." and "Geoffry St. Leger, gent." among the burgesses of the Catholic corporation, with Knaresboroughs, Leys and Archers (Vallancey, 1786).
- [FACT] Sydney counts 4,000 outlaws in Ireland in October 1692, most of them very poor; 5,373 by 1699: outlawry was a mass procedure.
- [FACT] On 30 March 1729, Robert St Leger of Fennerstown (Newtown) marries Elinor Ryan, of Cashel (Registry of Deeds, memorial no. 44049): the Newtown branch lives on after 1695.
- [NEGATIVE FACT] No Kilkenny St Leger in the other sources searched. Murtagh's book, expected in 2026, is now announced for May 2027; a message to the author is ready.

> [!NOTE]
> Report no. 11 is completed (7 pages). Two online sources remain blocked from the cloud and must be opened in a browser: the Chichester House claims (1701) and the Irish Commons Journals, vol. 2 (Google Books). Nothing has been sent.

### The 1700 claims: Newtown forfeited from Geoffrey, and St Legers as witnesses in Kilkenny from 1660 to 1689

Discovery, Correction · Files: EXIL.md §3.7, SOURCES.md §6.9, notes/2026-11-13-rapport-11.md, notes/Rapport-11-Proscrits-rapparees-1691-1696.pdf, notes/img/2026-11-13-chichester-*.jpg

- Engue opens in his browser the list of claims at Chichester House (Dublin, 1701), blocked from the cloud, and searches "Leger", "Archer" and "Newtown". The ten "Leger" hits are re-read on his screenshots.
- [FACT] P. 354: "Martin St. Leger" (deed of 4 April 1683) and "Ellen St. Leger, Wife of Geoffery St. Leger" (a third of the lands for her life, 24 April 1683) claim on "Ballyfennow, Kilnebole" (Newtown), late proprietor "Geoffery St. Leger"; witness "Law. St. Leger"; both claims dismissed.
- [FACT] St Leger witnesses to Kilkenny deeds: George (1660, 1671/2, with John Knaresborough), Patrick (1672, with Peter Archer), Laurence (January 1684), Anthony (1685, 20 December 1689); John an arbitrator with James Bryan for Luke Archer's widow (November 1684).
- Correction: Michael did not save Newtown, which was forfeited from his father; the family got it back before 1729 by unknown means.
- [HYPOTHESIS] Ellen is the "Helena Knaresborough" of the 1777 pedigree; Geoffrey may still be alive in 1700 ("Wife", not "Widow"); Lawrence is Laurent, in Kilkenny in 1683-1684.

> [!NOTE]
> No St Leger widow claims a jointure in 1700: nothing dates the deaths of 1691 to 1695. Report no. 11 completed (9 pages, five questions for the father). Next online lead: the 1703 book of sales, to find who bought Newtown.

### The 1702-1703 sales: Newtown was not sold

Discovery, Lead · Files: EXIL.md §3.7, SOURCES.md §6.9, notes/2026-11-13-rapport-11.md, notes/Rapport-11-Proscrits-rapparees-1691-1696.pdf

- The 1703 book of sales (*Book of Postings and Sale*) is not digitised. Its enrolled sales are abstracted in the fifteenth report of the Irish Record Commission (1825), pp. 348-396, on archive.org.
- [NEGATIVE FACT] No sale of Ballyfennow, Kilnebole, Fennerstown or of any estate of Geoffrey St Leger.
- [FACT] The Archers sold: Coniger (Henry Archer) to Marmaduke Coghill, 9 June 1703; a house of William Archer, son of the late Luke Archer, to Stephen Sweet, 23 June 1703.
- [HYPOTHESIS] Newtown remained unsold or was recovered by the family, which would explain Robert St Leger at Fennerstown in 1729.

> [!NOTE]
> The abstracts, drawn from Lodge's manuscripts, cover enrolled sales only. To learn how the family got Newtown back: the papers of the trustees of the forfeited estates, still to be located.

## 2026-12-04

### The repository becomes public, with a method kit for other families

Folder · Files: kit-recherche-familiale/, README.md, CLAUDE.md

- Engue decides to make this repository public, so that a friend can use it to research his own family. Everything in it becomes readable: the name of Engue's father, the summary of his emails, the family papers cited, the full history.
- [FACT] Checked beforehand: no personal email address, no phone number, no API key or password in the files or anywhere in the history (commits carry GitHub "noreply" addresses).
- The `kit-recherche-familiale/` folder takes up the method of this research, without any result: beginner's guide, rules for Claude, method, sources and APIs tested from the cloud, four agents, ten ready-made requests, report and copy-request templates, tools (`archive.py`, `pdf.sh`, `journal.sh`). It is installed by copying it to the root of a new repository (`GUIDE.md` §4, in French).
- [FACT] Engue makes the repository public and renames it `recherche-Famille-`: the GitHub API answers `"visibility": "public"` for `Engue75/recherche-Famille-`, and the old address redirects to the new one. The links in the kit and in `CLAUDE.md` point to the new name.

> [!NOTE]
> Engue makes the repository public in its GitHub settings (Settings → General → Danger Zone → Change visibility): a Claude cloud session is not allowed to change these settings. Once public, copies may remain even if the repository is made private again.

### The summary points to the public repository

Update · Files: SYNTHESE.md, Grove-Tullaghanbrogue-St-Leger.pdf, en/SYNTHESE.en.md, en/Grove-Tullaghanbrogue-St-Leger.en.pdf, pdf.sh

- The summary (French and English) now links to the public repository `Engue75/recherche-Famille-` instead of the former private repository "access on request". Both PDFs are rebuilt.
- `pdf.sh` now also works in a cloud session (Chromium from `/opt/pw-browsers`).

> [!NOTE]
> Built in the cloud, the PDFs use different fonts from the Mac and run to 9 pages instead of 8. Running `./pdf.sh` and `en/pdf-en.sh` on the Mac restores the usual layout and updates the Desktop copies.

### What the file was missing, recovered from the earlier conversations

New document, Update · Files: notes/2026-09-30-rapport-1.md, notes/Rapport-1-St-Leger-1597-1746.pdf, notes/img/2026-09-30-*.svg, sources/retour-3-pere-2026-10-07.md, HISTOIRE.md §2.3 and §4.3, EXIL.md

- Survey of the seven Claude conversations about the family (28 September to 4 December) against the repository: all the research content is there, except four points, added today.
- Report no. 1 in French ("Les St. Leger de Tullaghanbrogue, de Cromwell à la France, 1597–1746", 30 September), which existed here only in English: text taken from the original claude.ai document, with the 6 October corrections on the Cuffes; timeline and tree translated into French; 13-page PDF.
- The father's "Retour n°3" (7 October), copied word for word into `sources/`. Added to the file: Patrick son of Thomas and Patrick son of Edmund ruled out; the uncles' Table VIII, which dates the clerk's death to 1607 (February 1607-8); the patent "of 17 Dec. 1608"; Anthony († 1667), his widow Lucia Langton and their sons Edmond and Bartholomew; the marriage of Jean-Jacques-Maurice to Louise-Françoise "Robertston".
- Bernie Kirwan's advice (7 October) on the future of the work, and the father's idea of an English version of the "Bible".
- [FACT] The 1574 lease of the tithes goes to Jasper Horsey, following a 1537 lease to Walter Archer and Nicholl Kranesbrughe (Carrigan, vol. 3, p. 389, re-read on the image).
- [NEGATIVE FACT] "Wasseshayes", the old name of Sheestown (Carrigan, vol. 3, p. 223), has nothing to do with the St Legers.

> [!NOTE]
> The originals (the father's attachments, photos, .odt) stay outside the repository, on the Mac: deliberately, since the repository is public. Nothing dates or sources Jean-Jacques-Maurice's marriage. The "1627" in the father's email of 6 October is the inquisition of 18 January 1626-7, already in the file (§4.3).

### The origins of the family, and a tree of everyone in the research

Discovery, New document · Files: HISTOIRE.md §4.0 and §4.1, SOURCES.md §6.10

- [FACT] The oldest deed: "Willelmus de Sancto Leodegario" gives the church of St Nicholas of "Tulachbroc" to St Thomas's Abbey, Dublin, "for the salvation of my soul and of my lord, William Marshal", before 1208 (a witness, Meiler fitz Henry, is then justiciar of Ireland). Charter re-read on the image.
- [FACT] About 1247, in the partition of the Marshal inheritance, "William de St. Leger" owes one knight's fee for "Rosconnyl and Taluchambrok". Re-read on the image.
- [FACT] A William de St Leger and his wife Isabel give the monks of Duiske the river of their land of "Thulachanbroc", about 1235.
- [HYPOTHESIS] A William de St Leger, knight, seneschal of the liberty of Kilkenny about 1300, husband of Joan Purcell, may be the next link.
- [LEGEND] Robert de Saint-Léger is said to have helped William the Conqueror land in 1066 (a tradition of the Kent family, reported by Hasted). Domesday names no St Leger at Ulcombe in 1086.
- [HYPOTHESIS] Norman cradle: Saint-Léger, near Avranches, put forward by local scholars without any deed.
- [NEGATIVE FACT] No historian links the St Legers of Tullaghanbrogue to those of Kent.
- Family tree of the whole research: 96 people, the direct line according to the family and the strength of proof of each link, on a private claude.ai page.

> [!NOTE]
> Documentary gap from 1247 to 1543: no deed read names the lord of Tullaghanbrogue in between. Next documents: the Calendar of Ormond Deeds (online only on loan) and the Graves manuscripts. Oliver's father (Thomas according to the family, Edmund fitz Patrick according to Carrigan) remains unknown.

### Report no. 12 to the father: the origins and the tree; the tree readable on a phone

New document, Update · Files: notes/2026-12-04-rapport-12.md, notes/Rapport-12-Origines-et-arbre.pdf, notes/img/2026-12-04-*.jpg, HISTOIRE.md §4.0 and §4.1

- Report no. 12 (7 pages, in French): the oldest deed (before 1208) and the partition of about 1247, reproduced; the name, the supposed Norman cradle and the legend of 1066; the gap from 1247 to 1543; the tree of the senior branch in two images; what was added to the file; five questions for the father.
- The online tree now has a "list by generation" view, chosen by default on a phone: the direct line in a column, the other children folded under each generation, the Newtown branch apart.
- Cautions added in HISTOIRE.md: the end of Meiler fitz Henry's office in 1208 comes from the lists of justiciars, not re-read; Doneraile is to be verified.

> [!NOTE]
> The tree page is private on claude.ai: Engue has to share it for the father to open it. The report's questions bear mainly on the generations from 1774 to today, the largest gap in the tree.


## 2026-12-07

### Father's feedback on 1690-1696: the Anthony of 1690 was a London burglar

Discovery, Correction, New document, Folder · Files: EXIL.md §3.8, notes/2026-12-07-rapport-13.md, notes/docx.sh

- Catching up on the father's last two replies (13 and 16 November), which had gone unanswered: his summary "What became of them?" and his tree of the Tullaghanbrogue branch from 1641 to 1696, filed with all the attachments of October and November.
- [FACT] The English State Papers of 1690 cited by the uncles concern an "Anthony St. Leger" accused of burgling Lord Overkirk's house in London, not Anthony of Kilkenny.
- [FACT] The "Captain St. Leger" sought for high treason in August 1690 has neither first name nor regiment; [HYPOTHESIS] he is not John, already in France.
- [FACT] The Ballyfennon branch slab in St Canice's (James † 1597); at Burnchurch, an allied Nowlan family. [HYPOTHESIS] The "John Sallinger" who died about 1860 would be the son of Patrick and Mary Nowlan.
- Report no. 13 to the father, as PDF and Word, with report no. 11 in Word as he asked.

> [!NOTE]
> Three of the father's sources cannot be read online: Analecta Hibernica no. 22, Burtchaell (1888) and the Graves manuscript 2081. The uncles' photocopies have been requested, along with the pages of D'Alton on the rapparees.

### Two Lodge entries read on the image: Fennerstown in 1639, and another George St Leger in 1609

Discovery · Files: sources/lodge-patentes-1607-1639.md §7 and §8, EXIL.md §3.8

- [FACT] On 10 April 1639 James St Leger receives from the Crown "Tenorstowne, alias Ballyfenon, Killnebolt, Killbrenin, Lisdonin, & Gortglogh": this is Fennerstown, the land of the Newtown branch.
- [FACT] On 14 June 1609 Edmund St Leger of Tullaghanbrogue and a "George St Leger of Kilkenny, Merchant" jointly sell a moiety of Dowganston (Carlow). This George is not Edmund's son, who was then 6 years old.
- [HYPOTHESIS] The "Anthony St. Leger fitz George" outlawed in 1696 could therefore be the son of this merchant George, of the town branch, rather than of George of Tullaghanbrogue.
- Searches of the day with nothing new: the Dublin Registry of Deeds (1708-1850, all forms of the name) only gives the marriage settlement of Robert of Fennerstown (1729); the Virtual Record Treasury gives nothing for 1688-1700 or for Burnchurch; Gallica now blocks this machine.

> [!NOTE]
> The second reading of "fitz George" does not destroy the family's line of descent, but it shows that it rests on a first name borne by at least two Georges in Kilkenny. A document naming Anthony's father, or John's grandfather, is still to be found.

### In Engue's Chrome: 24 Ormond deeds in Dublin, and the St Leger files of the BnF

Discovery, Source · Files: HISTOIRE.md §4.1, SOURCES.md, EXIL.md §3.3 and §3.6

- [FACT] The catalogue of the National Library of Ireland describes 24 original St Leger deeds in the Ormond archives, from 1235 to 1613. They fill the 1247-1543 gap: William grants lands in Rosconnell to his son James in 1317, a John St Leger appears in 1333 and 1366, a Henry in 1428, and Edmund and Oliver Sentleger lease Rosconnell to the Bergyns and Mac Gillepatricks from 1500 to 1537.
- [FACT] In 1613 the mayor of Kilkenny is ordered to inquire into the estate of a deceased "James St. Leger". [HYPOTHESIS] James of Ballyfennon or a namesake.
- [FACT] Ulysse Robert's repertory (BnF) gives the "Saint-Léger" files of the Cabinet des titres: Pièces originales 2760, Dossiers bleus 388, Nouveau d'Hozier 206, Chérin 183. The ND 206 reference given by the father is correct. Gallica blocks Engue's address, even in his browser.
- [FACT] At Kew, the catalogue confirms John St Leger among the French officers taken in Scotland in 1746 (SP 36/85 to 36/161). The English search across all spellings (Sellinger, Sentleger, Sallinger, Leidger…) adds no St Leger from Kilkenny.

> [!NOTE]
> The Ormond deeds can be read in full in Curtis's *Calendar of Ormond Deeds*, or on site at the NLI (manuscripts reading room). JSTOR (Analecta Hibernica no. 22) requires a free account that Engue must create.

### French search across all spellings: Louis-Justin, engineering cadet in 1793

Discovery · Files: EXIL.md §3.6

- [FACT] The *État militaire de France* for 1793 names "Saint-Léger (Louis-Justin-Joseph de), détaché à Saint-Omer", a cadet second lieutenant of the Mézières school of military engineering.
- [TO BE VERIFIED] The same volume lists a second lieutenant "Saint-Léger (Michel)" in the 87th regiment, the former Irish regiment of Dillon. The family does not know him.
- Nothing else in the printed books read (Lart, O'Hart, Chaix d'Est-Ange, La Chenaye-Desbois, États militaires 1758 to 1793).

> [!NOTE]
> French online archives (Archives nationales, BnF catalogue) cannot be read by script: the next step goes through Engue's browser.

### Analecta Hibernica no. 22 read: the five outlawed St Legers and Michael admitted under Limerick

Discovery, Source · Files: EXIL.md §3.8, notes/2026-12-07-rapport-13.md

- [FACT] The list of persons outlawed for high treason in Ireland published by Simms (1960) names "Anthony St Leidger, gent" (Kilkenny city), "Geoffrey St Leidger, Newtowne" and his son "James St Leidger FitzJeffery", "Geoffrey St Leidger, Dysort" and "Patrick St Leidger, Tullaghane".
- [FACT] Michael St Leger of Fennerstown is admitted to the benefit of the articles of Limerick on 17 May 1692: the date the father gave.
- [FACT] No John, no Laurence, and no St Leger in 1694. Patrick and Geoffrey of Dysart are in two different lists.
- Parish registers: Pas-de-Calais is offline (new website); in Lille, the online Saint-Sauveur registers jump from 1715 to 1737, so no baptism of Jean-Bertin (1724).
- Report no. 13 completed with all this before it is sent to the father.

> [!NOTE]
> Read in Engue's browser, on his free JSTOR account (one of the ten monthly reads).

### The full text of the Ormond deeds: four generations of lords, and the Loughill exchange before 1589

Discovery, Source, Correction · Files: sources/actes-ormond-curtis.md, HISTOIRE.md §4.1 and §4.7, SOURCES.md

- [FACT] The six volumes of Curtis's *Calendar of Ormond Deeds* (1932-1943) are free PDFs on the [Irish Manuscripts Commission's website](https://www.irishmanuscripts.ie/digital/Calendar%20of%20Ormond%20Deeds%20Vol.%20I.%201172-1350/Calendar%20of%20Ormond%20Deeds%20Vol.%20I.%201172-1350.pdf) (here vol. I). They give the text of almost all the St Leger deeds at the NLI, and some forty further mentions: full survey in `sources/actes-ormond-curtis.md`.
- [FACT] On 20 November 1550, Patrick Sentleger of Tullaghanbrogue sets out his descent before the Court of Chancery: his great-grandfather Patrick, then Edmund, then Oliver, then himself (read on the page image).
- [FACT] In 1543-1544, James of Ballyfennon proves the possession of his grandfather Patrick and his father William; Katherine St Leger, a widow aged 90, daughter of Patrick, gives evidence. A "Patrick Sieger alias de sancto Leodegario, principal of his nation" is at Burnchurch in 1494.
- [FACT] Tullaghanbrogue is half a knight's fee owing 20 shillings of royal service around 1400; around 1413 they are paid by a Richard St Leger. William de St Leger is seneschal of Kilkenny in 1312.
- [FACT] Between 1589 and 1593, Ormond tenants depose that the earl holds Loughill "accordinge the exchannge past betwene his lordship and St. Leger": the fines of 1611 confirm an exchange already made.
- Corrections: the 1550 "grant" is a five-year lease to James St Leger, vicar of Knocktopher; the 1576 lease is to Patrick St Leger "of Kilkenny". [HYPOTHESIS] The deed dated 1333 has the same witnesses as the one of 1428: it may be of 1429.

> [!NOTE]
> The deeds of 1604, 1611 and 1613 (D. 3411, D. 3488, D. 3547) are later than Curtis: only a copy requested from the NLI will give their full text. The pages of Curtis's volumes that mention the St Legers are gathered in "Pièces jointes" on the Desktop.

### Report no. 14 to the father: the Ormond deeds, and the Patrick "of Kilkenny" identified

New document · Files: notes/2026-12-07-rapport-14.md, notes/Rapport-14-Actes-Ormond-1282-1603.pdf, notes/img/2026-12-07-ormond-*.jpg, HISTOIRE.md §4.1, sources/actes-ormond-curtis.md

- Report no. 14 to the father, as PDF and Word: Curtis's Ormond deeds, with five page extracts (Richard around 1413, the 1428 deed, the 1544 witnesses, the 1550 decree, the Loughill exchange).
- [STRONG HYPOTHESIS] Curtis's Patrick St Leger "of Kilkenny" (1576-1603), the earl's receiver in 1595 and clerk of the Crown for the county in 1596, is Carrigan's clerk: second son of James of Ballyfennon, died 21 February 1607-8. He is not the Patrick of Tullaghanbrogue of 1550.

> [!NOTE]
> Questions put to the father: does the uncles' book give the line Patrick → Edmund → Oliver → Patrick, or a Katherine St Leger? Do the Richard of 1413 and the Henry of Kilkenny of 1428 mean anything to him?

### Mathieu and Marie-Louise Dubois in the registers: FamilySearch, and the Lille indexes

Discovery, Source · Files: EXIL.md §3.1

- [FACT, index] FamilySearch (Engue's free account): marriage of Jean Bertin St Leger, son of Mathieu and Marie Louise Dubois, to Marie Françoise Josephe Courtin, Saint-Omer, 12 November 1771. The parents given by Carrigan and Pattou are in a register entry.
- [FACT, index] Burials at Saint-Omer of Antoine "de Leger" (16 May 1747, Pattou's date) and of Marie Louise Dubois, Mathieu's widow (29 March 1774, aged 82).
- [FACT, index] Mathieu's children: Richard Magloire (Arras, 1726), Bregitte Christine (Condé, 1732), Marie (buried at Lille, 1736), Guillaume Joseph (Lille, 1737, later godfather of Louis-Justin). The towns follow Pattou's garrisons.
- [FACT, index] Jean Jacques Maurice St Leger and Louise Isabelle Françoise Robertson have a daughter at Saint-Omer in 1800: the father's "Robertston".
- [FACT] The baptism indexes of six Lille parishes (Saint-André, Sainte-Catherine, Saint-Étienne, Madeleine, Saint-Maurice, Saint-Pierre) do not have Jean-Bertin in 1724; Saint-Sauveur, his parish according to Pattou, is missing online from 1716 to 1736.

> [!NOTE]
> Indexes only: the images of the entries are not shown, and the Pas-de-Calais registers are offline. Lille has a local Saintleger family (1655-1792), with no known link. Pattou's Richard (born 1710) cannot be Mathieu's son; the Richard Magloire of 1726 could be the Richard of Fontenoy (hypothesis).

### Deep digging: a new method and a first project, 1690-1696

Dossier, New document · Files: fouille/, .claude/agents/fouilleur.md, notes/2026-12-07-methode-fouille.md

- New `fouilleur` ("digger") agent, also copied into the kit: read around each mention, follow the network of relatives and associates, trace historians' footnotes back, read the other side's records, re-read the silences, and sweep every API and full-text corpus with every form of the name and every place-name the branches go by. Engue's decision: every search now goes through it.
- `fouille/` notebook: coverage map (reading level of each source for 1690-1703), network (Archer, Knaresborough, Lee, Meagh, Rothe, Baron…), footnotes to trace.
- Note no. 15 to the father (PDF and Word): the method, where his highlighted sources from the 1690-1696 summary stand, the documents to ask for.
- Three digs launched: justice and forfeitures 1690-1696; Kilkenny after 1696 (sureties of the 1704 priests, converts, wills); the move to France.

> [!NOTE]
> New leads to test: Patrick's "five priests" could be sureties in the 1704 registration of priests (hypothesis); the inquest of 25 April 1694 still has no identified source.

### 1690-1696 pilot: five digs, Patrick's five priests, the "beyond the sea" procedure of 1696

Discovery, Correction, New document · Files: fouille/rapports/, notes/2026-12-07-demande-shd.md

- [FACT, checked on the image] Printed list of the priests registered in July 1704 ([archive.org](https://archive.org/details/bim_eighteenth-century_a-list-of-the-names-of-t_1705/page/n76/mode/1up), fol. 37-38): "Patrick St. Leger of the City of Kilkenny, Merchant" stands surety for £50 for five priests (Ryan, Headen, Michael Phelane, Martin Archer, Marcus Shee), £250 in all, the sum of the family tradition. It is a surety for good behaviour, not sponsorship.
- [FACT, checked on the image] 17th Report of the Deputy Keeper (1885), pp. 16-18 ([archive.org](https://archive.org/details/op1251609-1001)): commission of 24 February 1696 to find who were "in rebellion in parts beyond the sea"; Kilkenny inquisitions on 6 March 1696; proclamation for the city of Kilkenny on 6 November 1696 (the date of Anthony's outlawry). The 1691 outlawries are of 20 April (county, Gracetown) and 21 April (city, Tholsel).
- Correction: no Kilkenny inquest of 25 April 1694 in the sources read; the five St Legers were outlawed in April 1691.
- [FACT, checked on the image] Chichester House (1701), read in Engue's browser: Anthony St Leger witnesses two Rothe family deeds, at Kilkenny (29 November 1685, Edward Cadan's stone house) and in 1689 (John Roth's estate, former proprietor Michael Roth).
- Digs C, D, E: nothing on the orphans' crossing or on Anthony's fate after 1696; 1695-1696 act against sending children abroad (7 Will. III c. 4, OCR only); no muster rolls before 1716 at the SHD: a request is drafted on the War correspondence (GR A1 1285, 1329…).

> [!NOTE]
> [STRONG HYPOTHESIS] In March 1696 Anthony was held to be a refugee beyond the sea, not dead; the inquisitions themselves burned in 1922. That the "fitz George" outlaw is the orphans' grandfather (son of Geoffrey in 1777) remains to be proved.

### Chichester House read in full: the list of St Legers is complete

Check · Files: fouille/rapports/2026-12-07-chichester-lu-en-entier.md, notes/img/2026-12-07-chichester-*

- Engue downloaded both digitised copies of the 1700 list of claims ([4GhZ](https://books.google.com/books?id=4GhZAAAAYAAJ), annotated by hand; [m2NZ](https://books.google.com/books?id=m2NZAAAAYAAJ), unannotated). Both were read in full, with every form of the name and every place-name, and each mention was checked on the image.
- [NEGATIVE FACT] The book holds only the ten St Leger entries already found on 13 November (report no. 11): no entry hidden behind Google Books' 10-result limit. No mention of Tullaghanbrogue, Dysart, or the forms "Sentleger" or "Sellinger".
- [FACT, checked on the image] The handwritten decisions in the annotated copy: "Dismist" for Martin St Leger (no. 3094) and for Ellen, wife of Geoffrey (no. 3097); Margaret Archer is allowed "as to Closhduff" in John St Leger's arbitration (no. 2628).

> [!NOTE]
> These decisions are the annotation of a single copy. The Irish Manuscripts Commission edition (2025) would show whether they are final decisions.

### New family tree, with the findings in red

New document · Files: arbre/construire.py, arbre/arbre.html, arbre/Arbre-St-Leger.pdf

- Tree redrawn from the father's tree (1641-1696) and the 4 December tree, updated with the findings up to 7 December: 53 people on three plates (the origins 1200-1597, Tullaghanbrogue 1597-1696, France 1696 to today), plus the ten findings that change the tree.
- Key: red box = person found by the research (19); red dot = new fact about a person already known (15); gold = direct line; solid line = link written in a record, dashes = family or to be checked, dots = hypothesis or unknown generations.
- Page on [claude.ai](https://claude.ai/artifact/TUXh8k6YPvz7NZu2vEbifE) (private) and a 4-page A3 PDF on the Desktop (no. 17).

> [!NOTE]
> Statuses are those of the research file: the direct line after 1597 and most dashed links come from the family. The link between the Patrick of 1494 and the two branches is a hypothesis and is drawn as one.

### Report no. 18 to Father: the 1690-1696 pilot checked on the pages

New document, Discovery, Correction · Files: notes/2026-12-07-rapport-18.md, EXIL.md §3.9, fouille/rapports/

- The five diggers (justice, Kilkenny, the passage to France, the crossing seen from France, Chichester House) finished their second pass. The key facts were checked again on the page images.
- [FACT, checked on the image] "Witness, Pat. St Leger" to the will of Martin Archer, of the city of Kilkenny, 13 May 1729 ([Lawrence-Archer 1867, p. 230](https://archive.org/details/jstor-25502697/page/n18/mode/1up)).
- [FACT, checked on the image] John Nowlan, Patrick's co-surety in 1704, is on the list of Kilkenny citizens outlawed in 1690-1696 with both Anthony St Legers; Patrick is not ([Carrigan, vol. 3, p. 46](https://archive.org/details/historyantiquiti0003revw/page/n71/mode/1up)).
- [FACT, checked on the image] In March 1696 Michael Roth had sent his uncle's effects into France and Flanders ([CSPD 1696, p. 107](https://archive.org/details/calendarofstatep02grea_2/page/n158/mode/1up)): the circle whose deeds Anthony St Leger witnessed in 1685 and 1689.
- [FACT, checked on the image] Murtagh (Old Kilkenny Review, 1993): Richard Butler's regiment, with a St Leger officer, was disbanded on arrival in France in 1690 and its officers sent back to Ireland.
- [FACT, checked on the image] Fontenoy: O'Callaghan names a Captain "St. Leger" killed in Roth's regiment, but gives no Christian name.

> [!NOTE]
> The report is no. 18: no. 16 is the 7 December summary, no. 17 the family tree.

### The tree in English

New document · Files: arbre/textes-en.json, arbre/construire.py, en/arbre-en.html, en/St-Leger-Family-Tree.pdf

- English version of the tree, same layout: page on [claude.ai](https://claude.ai/artifact/5Lp8NJRMshNiVVmnt7ooQx) (private) and an A3 PDF in "English version" on the Desktop (no. 17).
- Build: `LANGUE=en python3 arbre/construire.py --pdf`. The English texts are in `arbre/textes-en.json`; the script stops if a French text of the tree has no translation.

> [!NOTE]
> Any change to the French tree (`PLANCHES` in `construire.py`) must be carried into `textes-en.json`, then both versions rebuilt and republished.

## 2026-12-08

### The Pattou genealogy re-read: 1783 proofs, "executions", medieval line

Correction, Discovery, Lead · Files: EXIL.md §3.10, HISTOIRE.md §4.1, fouille/rapports/2026-12-08-F, -G, -H

- [FAIT] Pattou built his compilation from a document "established by a member of the family" ([PDF](http://racineshistoire.free.fr/LGN/PDF/Saint-Leger.pdf), p. 1): after 1600 he copies the family papers and does not confirm them.
- [FAIT NÉGATIF] No execution is attested for James (1691) or Michael (1695); Michael was admitted to the Articles of Limerick on 17 May 1692 (*Analecta Hibernica* no. 22).
- [FAIT, read on the image] Only one "Saint-Léger (Saint-Omer), 1787" in La Roque and Barthélemy's catalogue of proofs ([view 29](https://archive.org/details/cataloguedespreu00laro/page/n29/mode/1up)); Pattou's reference "Nouveau d'Hozier 206" concerns another family (Laonnois).
- New source: Brooks, *Knights' Fees* (1950), on the St Leger fee of Obargy and Tullaghanbrogue. Pattou's 1247-1543 line: names partly confirmed (1317, 1366, 1385, 1413, 1428, 1494), two points contradicted, marriages and the Sussex connection not found.

> [!NOTE]
> To open by hand: Geoffray's repertory (1894). To request: the Genealogical Office, Dublin (Hawkins document of 24 February 1783), and from Engue's father the exact text of the "James condemned in 1695" deed.

### Report no. 19 to Engue's father: the Pattou genealogy re-read

New document · Files: notes/2026-12-08-pattou-relu.md, notes/Rapport-19-Pattou-relu.pdf

- Summary of the day's three checks (1783 proofs, 1691 and 1695 executions, the 1247-1543 line), with the table of verdicts. 4-page PDF on the Desktop (no. 19).

> [!NOTE]
> The document is ready to attach to the next email to Engue's father.

### Summary of 7 and 8 December

New document · Files: notes/2026-12-08-sommaire.md, notes/Sommaire-7-8-decembre.pdf

- Summary of reports no. 13 to 19 in the report layout (5 pages), with a detailed part on the two orphans (1695-1696): the 1695 Act, grandfather Anthony "beyond the seas", the Rothe network, the Brest and Saint-Malo privateers, arrival in Lee's regiment. PDF on the Desktop (no. 20). Replaces the first one-page version, judged too short.

> [!NOTE]
> Summary only: each point refers to its report, where the sources are.

### Bernard de Saint-Leger's essay (1972) on the origins

New document, Check · Files: fouille/rapports/2026-12-07-F-bernard-1972-origines.md, SOURCES.md, notes/img/2026-12-08-mabille-1038-villa-pari.jpg

- Engue found on [stleger.info](https://www.stleger.info/les72StLeger/region4/78.familledesaintleger.htm) "Robert de Saint-Léger et le pays d'Yvelines", written by Bernard de Saint-Leger in June 1972 (Prix de l'Yveline). The author writes "our family" and cites Molloy's genealogy as "family archives". His thesis: the companion of 1066 came from Saint-Léger-en-Yvelines, not from Normandy.
- [FACT, checked on the image] The charter of 1038-1040 he cites exists: "S. Rotberti de Villa Pari vel de Sancto Leodegario", among the witnesses of Gelduin, viscount of Chartres ([Marmoutier cartulary for the Dunois, Mabille 1874, ch. XXI, p. 22](https://archive.org/details/cartulairedemar00abbegoog/page/n95/mode/1up)).
- The digger re-read the five charters cited. "Gruyer", "Vilpair" and "vassal of Gilduin" are Bernard's own deductions. No source proves the link between this Robert of Chartres and the man of 1066. Two notes in the essay need correcting (Salzmann is in fact Ellis; the Duchess of Cleveland does not say "ridiculous").
- The BnF holds *Les Saint Léger à travers l'histoire*, by Maurice and Bernard de Saint Leger (Jarrie, 1989 and 1991, 566 pp.): perhaps the uncles' book.

> [!NOTE]
> Pattou (2023) repeats this thesis as fact: his eleventh-century generations are therefore not an independent source.

### The Hawkins certificate of 1783 found, and a branch that stayed in Dublin

Discovery · Files: EXIL.md §3.11, fouille/rapports/2026-12-07-F0-navigateur-burtchaell-genealogical-office.md, -F1-, -F2-, -F3-

- Three diggers looked for ways into the blocked sources; several open in Engue's Chrome (Google Books, the NLI catalogue, HathiTrust, FamilySearch). British History Online and Gallica set a CAPTCHA: not bypassed.
- [FACT, checked on the image] Genealogical Office, GO MS 165, pp. 379-380 ([NLI](https://catalogue.nli.ie/Record/vtls000530399)): the pedigree of "Captn. John St. Leger Knight of Saint Louis now of St. Omer", from Geoffry of Newtown to Louis-Justin and Jean-Jacques-Maurice, certified by William Hawkins, Ulster King of Arms, at Dublin on 24 February 1783. A later pencil note: "This Geoffrey had no son named Anthony".
- [FACT, checked on the image] *Registered Pedigrees* vol. 22, pp. 141-142 ([NLI](https://catalogue.nli.ie/Record/vtls000530603)): an 1847 pedigree of a Dublin branch. It gives John of Newtown and Helen Leigh two sons who stayed in Ireland, John of Kilkenny (will of 1 December 1737) and Richard.
- [FACT] Burtchaell (1888), read in full view: George St Leger of Tullaghanbrogue married Margaret Rothe in 1621 (p. 30); Ellen Meagh "married —— St. Leger" (p. 77). No "Patrick Salinger, 1702" anywhere in the book.
- [FACT] Martin St Leger of Kilkenny, "Clke", conformed in 1704 (Convert Book); Convert Rolls index: Martin, 5 December 1712.
- [NEGATIVE FACT] Louis-Justin is not in Geoffray (1894); no Irish St Leger in the State Papers of 1694-1697 nor in the Registry of Deeds volumes published by the IMC.

> [!NOTE]
> Neither pedigree names George or Tullaghanbrogue. [HYPOTHESIS] The John of 1737 would be a brother of Mathieu and Antoine; his will and Henry Meagh's are the next documents to find. Ask Engue's father for the source of "Patrick Salinger, 1702".

### The 1989-1991 book: not online; "baron de Tullaghane" in 1947

Check · Files: fouille/rapports/2026-12-08-G-livre-1989-en-ligne.md

- [FACT] *Les Saint Leger à travers l'histoire*, by Maurice and Bernard de Saint Leger (Jarrie): vol. 1 in 1989 (VI-566-79 pp.), vol. 2 in 1991 (220-XXIV pp.) ([BnF, vol. 1](https://catalogue.bnf.fr/ark:/12148/cb350584484); [vol. 2](https://catalogue.bnf.fr/ark:/12148/cb35511711z)). [NEGATIVE FACT] No version online, whole or in extracts (archive.org, Open Library, Google Books, HathiTrust, Calameo, Scribd, stleger.info). Engue's father has a copy.
- [FACT] [stleger.info](https://www.stleger.info/annonces/fourretout34.htm): among the children of Justin Maurice de Saint Léger (1829-1896), "Henri Edouard de Saint Léger 1876-1947 baron de Tullaghane". The Irish place-name was still borne in the French branch in the twentieth century.

> [!NOTE]
> [HYPOTHESIS] Justin Maurice may be the "Monsieur Jean Maurice de St. Leger, Paris" who supplied the pedigree printed by Carrigan (vol. 3, p. 203).

### Report no. 20 to Engue's father: the Dublin registers

New document · Files: notes/2026-12-08-registres-de-dublin.md, .gitignore

- The Ulster certificate of 24 February 1783, the pencil note against Geoffry, the 1847 pedigree of the Dublin branch, Burtchaell and Martin St Leger, with the three images from the registers. 5-page PDF on the Desktop (no. 21).

> [!NOTE]
> The images from the National Library of Ireland (reproduction rights) stay out of the public repository: `notes/img-nli/` and this report's PDF are excluded by `.gitignore`. Only the text is published.

### Summary of 7 and 8 December (no. 22)

New document · Files: notes/2026-12-08-synthese.md, notes/Synthese-8-decembre-2026.pdf

- Summary for Father of reports nos. 18 to 21 and the no. 20 overview, with what was found since: Chichester House read in full, Patrick a witness in 1729, John Nowlan outlawed, Bernard de Saint-Leger's essay (1972), the 1989-1991 book and the "baron de Tullaghane" of 1947. 8-page PDF and Word, on the Desktop as no. 22.

> [!NOTE]
> No new discovery in this document: it repeats facts already in the journal.

### Lost between France and the British Isles (1690-1700)

Lead, Discovery · Files: EXIL.md §3.12, fouille/rapports/2026-12-08-I, -J

- [FAIT NÉGATIF] No St Leger of Kilkenny in the inventories of the War, Navy and Foreign Affairs archives (1690-1700), nor among the Jacobites who came back from France without leave (CSPD 1693-1697).
- [FAIT] Returning from France without licence was high treason in England from 1696, and had to be declared in Ireland before 1698: a return by John in 1694 would have been clandestine.
- [FAIT] Children crossed with exchanged prisoners (February 1692); a packet boat from Brest was wrecked at Kenmare in November 1690.
- [FAIT] Kilkenny's Catholic registers begin in 1754: Mathieu's birth and John's burial rest on no register.

> [!NOTE]
> The decisive documents are not indexed by name: SHD A1 1081-1083 (Irish refugees in France, 1691), AN Navy B3 (ports of Brest and Saint-Malo), Saint-Malo admiralty (AD 35, 9 B), Brest registers 1690-1696 online, to be browsed.

### Reports no. 19 and 20 corrected: the Hawkins certificate was already found

Correction · Files: notes/2026-12-08-pattou-relu.md, notes/2026-12-08-sommaire.md, EXIL.md §3.10

- Both reports asked for the Ulster King of Arms Hawkins certificate (24 February 1783) from the Genealogical Office in Dublin. It had already been found and read the same day in another session (GO MS 165, pp. 379-380, EXIL.md §3.11). Text corrected, PDFs rebuilt on the Desktop.

> [!NOTE]
> The certificate attests the 1777 chain on Jean-Bertin's documents: it is not independent proof, and a pencil note on it disputes the first link.

### Book of Outlawries, licences to return, Kew, English Treasury, Scotland: one name, "Joffry St. Leger"

Check, Discovery · Files: fouille/rapports/2026-12-08-K-outlawries-licences-kew.md, fouille/rapports/2026-12-08-K2-tresor-ecosse-navigateur.md, notes/img/2026-12-08-nai-priv67-2459-f51-joffry.jpg

- [FACT, checked on the image] The "Book of Outlawries", TCD MS 744, is the former N.1.3 edited by Simms in *Analecta Hibernica* no. 22 (Abbott's 1900 catalogue, p. 124): no second witness. The pardons (ff. 140v-186v) and grants (ff. 197v-226) remain to be read, by appointment at Trinity.
- [NEGATIVE FACT] Licences to return and surrenders of 1697-1698: no named trace in the Virtual Record Treasury nor in SP 63/360 (Kew). The originals, if they survive, are at the National Archives of Ireland (reading room).
- [FACT] At Kew, the manuscript registers cited by the calendar are SP 44/344, 345 and 346 (1693-1697), not digitised: to be read on site or by paid research.
- [NEGATIVE FACT, read in Chrome] English Treasury accounts 1689-1700 (BHO, vols. 9-15): the only "Anthony St Leger" is the London man already ruled out (rewards of 1695 and 1697). Scottish Privy Council 1692-1700 (SPCR): no form of the name.
- [FACT, checked on the image] National Archives of Ireland, [PRIV/67/M/2459, f. 51](https://by2022-prod.adaptcentre.ie/loris/NAI_PRIV0067_M_2459_0051.jpg/full/1500,/0/default.jpg), "Cases of Remainders in the Crowne" (1697-1698 per the catalogue): "Joffry St. Leger Com Kilkenny", in the list of those "who are left in upon remainders".

> [!NOTE]
> [HYPOTHESIS] This is Geoffrey of Newtown, whose 1683 settlement (Ellen's dower, remainder to Martin) appears at Chichester House. The whole volume (212 images) remains to be read around it.

### The two orphans: Mathieu at Culloden in an independent source, a "St. Leger" company in 1729 and 1737

Discovery, Lead · Files: EXIL.md §3.13, fouille/rapports/2026-12-08-K-antoine-1696-1747.md, fouille/rapports/2026-12-08-L-mathieu-1695-1746.md, fouille/rapports/2026-12-08-M-arrivee-ports-1695-1696.md, fouille/rapports/2026-12-08-N-irlande-testaments-1720-1740.md

- [FACT] Glasgow *Jacobite Officers* database ([Wayback copy](https://web.archive.org/web/20250620161627/https://www.gla.ac.uk/schools/critical/research/researchcentresandnetworks/robertburnsstudies/ourresearch/jacobiteofficersdatabase/thedatabase/s/)): "ST LEGER, Mathieu. Captain, Artillery, Picquets. K, Culloden. Source: MR" (Livingstone, *Muster Roll*, 1984). First confirmation outside the family papers.
- [FACT] A "St. Leger" company in Lee's regiment in 1729 and in Bulkeley's in 1737 (Ó hAnnracháin 1999; *Irish in Europe* database). [HYPOTHESIS] The captain is Antoine; the registers give no first name.
- [FACT] Soldiers' orphans were taken only from the age of fourteen (Ó hAnnracháin, p. 3). [HYPOTHESIS] The cross of Saint Louis attributed to Antoine may be Jean-Bertin's.
- [FACT, checked on the image] Carrigan, vol. 3, pp. 202-203: wills of Robert (1730) and of John of Kilkenny (1737), who names his sister Catherine Archdekin. [HYPOTHESIS] Brother and sister of the orphans who stayed in Ireland.
- [FACT] Brest 1695-1696: registers of Sept-Saints and Recouvrance, not Saint-Louis (correction to §3.12).

> [!NOTE]
> The first name of captain "St. Leger" is on the first page of the Lee 1729 and Bulkeley 1737 muster rolls (SHD, 1 Yc). The 1723 dates need clearing up: marriage on 4 May, son "born 19 June".

### Report no. 23 to the father: the two orphans, Antoine and Mathieu

New document · Files: notes/2026-12-08-orphelins.md, notes/Rapport-23-Les-deux-orphelins.pdf, EXIL.md §3.13

- Everything known about Antoine and Mathieu, from Kilkenny to Saint-Omer and Culloden: family, the 1695-1696 departure, arrival, careers, possible brothers and sister left in Ireland, questions for the father. 6-page PDF, on the Desktop as no. 23.
- [FACT] Corrected reading of the 1847 tree: it makes John of Kilkenny (1737 will) a brother of the orphans, and Robert an uncle (EXIL.md §3.13 corrected).

> [!NOTE]
> The page-by-page reading of the port registers (Saint-Malo, Saint-Servan, Brest, Nantes, Saint-Malo admiralty, June 1695 - June 1696) is under way; the report marks it "in progress".

### George or Geoffry: the decree of innocence exists, Robert and John were brothers, the wills remain lost

Discovery, Correction, Lead · Files: EXIL.md §3.14, fouille/rapports/2026-12-08-K0-navigateur-familysearch-nli.md, fouille/rapports/2026-12-08-K1-testaments-1730-1737.md, fouille/rapports/2026-12-08-K2-decret-innocent-geoffry.md, fouille/rapports/2026-12-08-K3-correspondance-ulster-1777-1783.md, fouille/COUVERTURE.md, fouille/RESEAU.md, fouille/NOTES-A-REMONTER.md

- [FACT, checked on the image] Index to the decrees of innocents (15th Report, 1825, p. 536, [archive.org](https://archive.org/details/op1244157-1001/page/n519/mode/1up)): "Jeffry, v. 72" with George, James and Robert St Leger (Roll V, 1662-1663). The text of the decree is not online; an abstract of all the 1662-1663 decrees is at the NLI, MS 19,080, not digitised.
- [FACT, checked on the image] Court of Claims 1663, claim no. 382: Jeffery, "brother and heir" of James St Leger of Fennerstown, son of Robert, slain in the king's service without issue. No Anthony in these papers.
- [FACT, checked on the image] Registry of Deeds, memorial no. 58331 (1736): John St Leger of the city, "heir at Law to his brother Robt St Leger deced" ([FamilySearch](https://www.familysearch.org/ark:/61903/3:1:3Q9M-CSHS-G9DG-X)); memorial no. 44049: marriage settlement of Robert and Elinor Ryan, 30 March 1729.
- [FACT, OCR] Robert held Fennerstown, Kilnebole and Geoffry's lands from 1720, under a "Deed of Settlement", and sold them with John to Henry Hatch in June 1730.
- [NEGATIVE FACT] Wills of 1730 and 1737: no text online. Ulster's Office correspondence of 1777-1783: no item described in the accessible catalogues.
- [FACT] Corrections to the 1847 tree: decree of 1662-1663, not 1654; James died after 1635, not before 1630; Robert was the brother of John of Kilkenny, not his uncle.

> [!NOTE]
> [HYPOTHESIS] Geoffry, third son of Robert († 1635), was born about 1627-1636: three generations down to Mathieu (1695) fit badly. Nothing settles the question yet. Next: NLI MS 19,080, and the "Deed of Settlement" cited by Robert in 1720. FamilySearch full-text search stopped at HTTP 429, to resume slowly.

### Report no. 24 to Engue's father: answers to his 1690-1696 summary

New document · Files: notes/2026-12-08-reponses-recap-1690-1696.md, notes/Rapport-24-Reponses-recap-1690-1696.pdf, notes/Rapport-24-Reponses-recap-1690-1696.docx

- Point-by-point answer to the summary "What became of them? What happened between 1690 and 1696?" (ODT file received on 8 December), drawn from reports nos. 13 to 23 and digs K and K2. 10-page PDF, on the Desktop as no. 24, Word copy in "Versions Word".
- Corrections restated: Geoffrey of Dysart in *Analecta Hibernica* no. 22 (not 23), p. 43; Michael admitted to the Articles of Limerick on 17 May 1692 (not outlawed); no inquisition of 25 April 1694; Burtchaell pp. 34-35 has no "Patrick Salinger".

> [!NOTE]
> No highlighted passage in the ODT file received: the sources the father meant to flag are asked for again.

### Port registers 1695-1696 read page by page; report no. 25 to the father

Check, New document · Files: EXIL.md §3.13, fouille/rapports/2026-12-08-O, -P, -Q, -R, notes/2026-12-08-ports-et-george.md, notes/2026-12-08-george-ou-geoffry.md, notes/Rapport-25-Ports-et-George-ou-Geoffry.pdf

- [NEGATIVE FACT] Brest (Sept-Saints, Recouvrance) and Nantes (Saint-Nicolas, Saint-Similien, Sanitat, Toussaints), June 1695 - June 1696: no St Leger, Archer, Leigh, Rothe or Kilkenny, no Irish orphan. Saint-Servan 1695, same result. Saint-Malo practically unread.
- [FACT] Irish colonies in all three ports (privateers at Brest, Galway merchants and officers at Nantes); "Marguerite Power, of Waterford", widow, buried at Saint-Malo on 30 June 1695. [HYPOTHESIS] No link established.
- [FACT] Correction: admiralty register 9 B 555 starts in October 1696; the period is in 9 B 461-463.
- Report no. 25 to the father (6 pp., PDF and Word): the ports, and the "George or Geoffry" chapter from the other session. Report no. 23 also has its Word version.

> [!NOTE]
> Two readings stopped at Engue's decision (cost): Brest and Saint-Malo. Best remaining chance: the Saint-Malo captains' reports, 9 B 461 and 9 B 462 (about 280 pages). The register images are on the Desktop, not in the public repository.

### Reports no. 24 and 25 redone: "George or Geoffry" moves into no. 24

Update · Files: notes/2026-12-08-reponses-recap-1690-1696.md, notes/Rapport-24-Reponses-recap-1690-1696.pdf, notes/Rapport-24-Reponses-recap-1690-1696.docx, notes/2026-12-08-ports-1695-1696.md, notes/Rapport-25-Ports-1695-1696.pdf, notes/Rapport-25-Ports-1695-1696.docx

- At Engue's request, the "George or Geoffry" chapter becomes point 15 of report no. 24 (answers to the 1690-1696 summary), now 12 pages. Report no. 25 keeps only the port registers (3 pages); its files are renamed (`ports-1695-1696`). PDF and Word replaced on the Desktop.

> [!NOTE]
> No new discovery: the content repeats EXIL.md §3.14, already in the journal.

### The family tree becomes an engraving

New document, Update · Files: arbre/gravure.py, arbre/arbre.html, arbre/Arbre-St-Leger.pdf, en/arbre-en.html, en/St-Leger-Family-Tree.pdf, arbre/planches.html, arbre/construire.py

- Three styles proposed to Engue from Engue's Pinterest board (the engraved genealogy of the House of Orange, an engraved and hand-coloured tree with ribbons, a tree drawn in line on a museum wall), each built with the real data. Engue chose the engraving.
- The tree is now an engraved poster: one trunk for the direct line, from William (before 1208) to Enguerrand, the other people in cartouches among the foliage, the arms (azure fretty argent, a chief or) at the top and "Haut et bon" at the foot. Findings in red, new facts with a red dot, supposed links dotted, people with no known parent on a cut sprig.
- One-page PDF in A1, sharp at any size; on the Desktop as no. 17 (French and English), replacing the tree in plates. claude.ai page republished at the same link, in French and English.
- [FACT] Added from EXIL.md §3.14: Robert of Fennerstown and John "the last" linked as brothers (memorial 58331, 1736); red dot on Geoffrey of Newtown for the "innocent papist" decree of 1662-1663.
- The tree in three plates, with each person's notes, is still made by `construire.py`, now named `planches.html` (PDF `Planches-St-Leger.pdf`).

> [!NOTE]
> The engraving no longer tells a link proved by a record from a link handed down by the family: both are branches. The distinction remains in the detailed plates.

## 2026-12-15

### The sources ticked in the family book: Analecta Hibernica saved, the Graves manuscript found

Discovery, Correction, Source · Files: EXIL.md §3.8 and §3.15, SOURCES.md, notes/2026-10-12-demandes-copies.md (no. 7), fouille/rapports/2026-12-15-S-graves-2181.md

- Engue sends a photo of p. 558 of the uncles' book, with the sources to be found marked with a cross.
- [FACT] The Graves manuscript is [MS 2181 at the National Library of Ireland](https://catalogue.nli.ie/Record/MS_UR_035778), a volume of transcripts of inquisitions and records of Co. Kilkenny (16th and 17th centuries). It is not digitised. The father's summary read "2081", which is why it could not be found. It is the same volume as for the 1695 document on James.
- [FACT] *Analecta Hibernica* no. 22 checked on the image: Anthony, Geoffrey of Newtown and James on p. 42, Geoffrey of Dysart on p. 43, Patrick of Tullaghane on p. 44, Michael on p. 102. Pages saved in "Pièces jointes".
- [FACT] The book's "no. 23, p. 43" is a slip for no. 22: no. 23 dates from 1966 and its p. 43 is about the Earl of Desmond. [FAIT NÉGATIF] The list of outlaws of 1641-1647 published in no. 23 names no St Leger.
- [TO BE VERIFIED] Note 11 refers to a family paper: the copy of the 1696 proceedings against Anthony, certified in Dublin in 1907.

> [!NOTE]
> The content of MS 2181 has not been read: the copy request is written, not sent. The 1907 copy is the first item to photograph, since the original has been destroyed or unreadable since 1922.

### Beyond the Graves manuscript: nine printed inquisitions never opened before

Discovery, Source · Files: HISTOIRE.md §4.3 bis, EXIL.md §3.16, SOURCES.md

- At Engue's request, the content of MS 2181 is being sought elsewhere before a copy is ordered. First place: the [official collection of chancery inquisitions](https://archive.org/details/india.history.resource.77918), printed in 1826.
- [FAIT NÉGATIF] Its five Kilkenny inquisitions later than 1691 (1692-1698) name no St Leger: neither the 1695 document on James nor the 1696 one on Anthony is there.
- [FACT] Nine inquisitions from 1622 to 1640 name St Legers and had never been opened. In them Edmund of Tullaghanbrogue holds in trust, in 1606, the property of a Fitz-Gerald of Brownsford; Patrick of Kilkenny, in 1599, that of the Earl of Ormond; John of Kilkenny, in 1603, that of Edward Rothe.
- [FACT] A family new to this research: William and Ellen Blansfield, their son Thomas of "Cloghela", who died in 1627, and his son William, still a child.

> [!NOTE]
> Every St Leger entry in the Kilkenny indexes of this collection has now been read. It covers chancery only: the outlawries, tried elsewhere, are not in it. The search of the journals and of other copies is in the next entry.

### No equivalent of the Graves manuscript online, but a second source for Lucy Langton

Discovery, Correction, Lead · Files: EXIL.md §3.16, SOURCES.md, notes/2026-10-12-demandes-copies.md (no. 3), fouille/rapports/2026-12-15-T-ailleurs-que-2181.md

- [FAIT NÉGATIF] Kilkenny journals from 1849 to 1922, Hogan, Healy, Carrigan, record commissioners' reports: no transcript by Graves about a St Leger of 1691-1696, and no online copy of MS 2181.
- [FACT] The 1826 collection is not complete: in November 1859 Graves's society received [three inquisitions of 1692-1693](https://archive.org/details/jstor-25502575/page/n2/mode/1up) on supporters of James II that are missing from it. [HYPOTHESIS] The 1695 document on James may be of that kind.
- [FACT] The Langton genealogies of 1679 confirm the marriage: "[Lucy married Antho. St. Leger; has two sons Antho. & Bartho.](https://archive.org/details/thejournalofthekilkennyns5/page/n119/mode/1up)" According to Carrigan's 1906 letter, known through Engue's father, the sons were Edmond and Bartholomew: the disagreement is not settled.
- [FACT] In 1643 an Englishman accuses "Edmund Sellinger & Anthony Sellinger his brother", of Kilkenny, of taking his goods; Edmund is an apothecary and is said to have made gunpowder in two churches ([transcript](https://1641dep.abdn.ac.uk/items/show/37983.html)).

> [!NOTE]
> The request for a copy of MS 2181 is still justified. St Kieran's College also holds papers of Graves: the question has been added to the planned letter. No letter has been sent.

### Inventory of the Kew archives: 1,492 items; "John St Leger of Lisle" (1746); "Edward St. Leger of Tulleghabroeg" (1608)

Discovery, New document, Correction · Files: notes/2026-12-15-archives-de-kew.md, notes/Rapport-26-Archives-de-Kew.pdf, data/kew-inventaire.csv, fouille/rapports/2026-12-15-S-kew-inventaire.md, EXIL.md §3.17 and §3.13, HISTOIRE.md

- [FACT, catalogue entry] Prisoners on the *Winchelsea*, 14 June 1746: "John St Leger of Lisle" ([SP 36/84/1/100](https://discovery.nationalarchives.gov.uk/details/r/C15669866)). [STRONG HYPOTHESIS] Jean-Bertin, born at Lille.
- [FACT, calendar] 28 June 1608: "Edward St. Leger of Tulleghabroeg", constable of the barony of Shillelogher ([Carew papers](https://discovery.nationalarchives.gov.uk/details/r/fd9b19db-1be2-45f6-b5c4-248a298e000e)). [STRONG HYPOTHESIS] Edmund.
- [FACT, catalogue entries] February 1696: 500 French prisoners at Kinsale, and the transport *Betty* coming to carry them off. 1714: a young man of county Kilkenny shipped to Le Havre for Lee's regiment.
- Correction: the Glasgow database (Mathieu killed at Culloden) had been in the file since 9 October; the entry of 8 December wrongly gave it as new.

> [!NOTE]
> A catalogue summarises the documents: copies to be ordered from Kew, first SP 36/92/2/61 (place of birth, commissions). SP 63, SP 44 and SP 78 are described only by volume for 1695-1697.

### BnF: the family's Irish file found, with two letters by Jean-Bertin

Discovery, New document, Correction · Files: EXIL.md §3.18 (and §3.5, §3.6, §3.10), SOURCES.md, fouille/rapports/2026-12-15-W-nouveau-dhozier-206-gallica.md

- [FACT] The family's reference was right: [Nouveau d'Hozier 206, file 4640](https://gallica.bnf.fr/ark:/12148/btv1b10080281n/f350.item), contains "de St Leger (Famille Irlandaise)". Our note of 5 October said the opposite: corrected.
- [FACT] The [decree of 21 June 1783](https://gallica.bnf.fr/ark:/12148/btv1b10080281n/f363.item), known from the uncles' book, has now been read in a public archive: Louis XVI recognises Jean-Bertin as "Noble et Gentilhomme d'ancienne extraction" (noble and gentleman of ancient descent).
- [FACT] Jean-Bertin writes on [23 June 1783](https://gallica.bnf.fr/ark:/12148/btv1b10080281n/f359.item) that his original proofs were kept in Dublin, and on [1 February 1784](https://gallica.bnf.fr/ark:/12148/btv1b10080281n/f361.item) that a physician in Paris bearing his name is trying to attach himself to his family "by fraudulent means".
- [FACT] He was baptised at Saint-Sauveur, Lille, on 15 August 1724. His parents' marriage points to the parish of Saint-Aubert, Arras. Louis-Justin entered Rebais only in September 1783.
- [NEGATIVE FACT] Nothing Irish in Dossiers bleus 388; Pièces originales 2760 is not digitised; Louis-Justin is missing from Geoffray. [HYPOTHESIS] His certificate of 16 July 1783 was not copied into the register, which was only sampled.

> [!NOTE]
> The file does not settle "George or Geoffry": it starts from Geoffroy of Newtown and names neither George nor Tullaghanbrogue. Main lead: the originals kept in Dublin in 1783.

### Report no. 27 for Engue's father: d'Hozier's Irish file

New document · Files: notes/2026-12-15-dossier-dhozier.md, notes/Rapport-27-Dossier-d-Hozier.pdf (in French), EXIL.md §3.18

- File 4640 explained in six pages, with seven extracts: the "Famille Irlandaise" slip, the decree of 1783, Jean-Bertin's two letters and the translated Dublin pedigree.
- Three questions for Engue's father: does the family hold Hawkins's English original, returned in May 1784? The Dublin letter of 26 February 1783? What do the uncles know of Edmond, the physician?

> [!NOTE]
> Images published with the credit Gallica requires (non-commercial use). The report is on the Desktop, not yet sent.

### Lee's regiment in 1695-1696; the Kinsale letter read in full

Discovery, Correction · Files: EXIL.md §3.19, SOURCES.md, reports no. 20 and 23, fouille/rapports/2026-12-15-U and V

- [FACT] Colonel Lee serves in Germany in 1695, then with the army of the Meuse under Boufflers in 1696 ([Pinard, p. 598](https://gallica.bnf.fr/ark:/12148/bpt6k123003m/f617.item)-[599](https://gallica.bnf.fr/ark:/12148/bpt6k123003m/f618.item)).
- [FACT] That army is still camped at Gosselies, near Charleroi, [on 9 June 1696](https://archive.org/details/journaldang05dang/page/n433/mode/1up); [by the 21st](https://archive.org/details/journaldang05dang/page/n437/mode/1up) Versailles knows it has crossed back over the Sambre. [HYPOTHESIS, strong] The regiment is there when Antoine becomes a cadet, on 14 June according to the family.
- [FACT] April 1695: Irish tories join French privateers in Kerry "[in order to get away to France](https://archive.org/details/calendarofstatep05grea_0/page/n493/mode/1up)". Armed men, not children.

> [!NOTE]
> Correction: reports no. 20 and 23 cut the Kinsale letter short. It goes on to say that the privateers "pillage the country, damaging Protestant families". It does not mention passengers, and it is later than Antoine's entry into the regiment. A departure by privateer remains possible, without proof.

### The *Four Brothers* of Limerick, and a Waterford ship

Discovery · Files: EXIL.md §3.20, fouille/rapports/2026-12-15-W, fouille/RESEAU.md

- [FACT, catalogue entry] The [*Four Brothers*](https://discovery.nationalarchives.gov.uk/details/r/C18048453), taken in June 1695 between Limerick and La Rochelle, carried a single passenger, "Mr Connor", who hoped to become a physician. It is not the orphans' ship. No other trace of the vessel was found.
- [FACT, catalogue entries] Out of 2,141 entries for prizes of 1689-1697, none reports a child going from Ireland to France. They say nothing about ships that arrived safely.
- [FACT, catalogue entry] The [*Palm Tree*](https://discovery.nationalarchives.gov.uk/details/r/C18085739) of Waterford, taken in 1693 with the merchant Joseph Comerford, "may have sailed directly from Waterford to Calais with false papers". [TO BE VERIFIED] Whether he was related to the Comerfords allied to the St Legers.

> [!NOTE]
> The *Four Brothers* shows that a civilian was still attempting the crossing on a merchant ship in June 1695. It proves nothing about the orphans. Waterford, the natural port for Kilkenny, is worth pursuing.

### The orphans on a prisoner-exchange ship? The route existed, the proof does not

Discovery, Correction · Files: fouille/rapports/2026-12-15-X-prisonniers-kinsale-1696.md, EXIL.md §3.21 and §3.17, notes/2026-12-15-archives-de-kew.md (report no. 26)

- [FACT, OCR] In May 1694 the *Betty*, commander Francis Purchase, is to carry French prisoners from the gaols of England or Ireland to Saint-Malo ([CSPD 1694-95](https://archive.org/details/calendarofstatep05grea_0)). [FACT, catalogue entry] She returns from Saint-Malo to Plymouth on 25 April 1696 with 110 released prisoners ([ADM 106/491/328](https://discovery.nationalarchives.gov.uk/details/r/C9430864)).
- [FACT, OCR] On 11 February 1696 the wife and two children of a prisoner in London are allowed to embark in the next transport. [NEGATIVE FACT] No child travelling alone, no Kilkenny name.
- [FACT, catalogue entry] Objection: in February 1695 prisoners from Kinsale were to leave for Bristol ([ADM 106/471/198](https://discovery.nationalarchives.gov.uk/details/r/C16378077)).
- Correction: report no. 26 stated that the *Betty* was going to fetch the Kinsale prisoners; the entry says "there", which may also mean Falmouth.

> [!NOTE]
> [HYPOTHESIS] A possible route, but nothing puts the orphans on board. Still to be read: the Saint-Malo admiralty register, late February to early May 1696 (9 B 462).

### "The glass of the Saint Leger family": probably a wager cup

Discovery, Lead · Files: EXIL.md §4, fouille/rapports/2026-12-15-Y-verre-saint-leger.md

- Engue sends a photo of a book page, figure 3: "Le verre de la Famille Saint Leger (15°/16° siècle)" (The glass of the Saint Leger family, 15th/16th century). The book is still to be identified.
- [TO BE VERIFIED] A glass to be drained in one go, standing upside down on its rim, with a metal mount: a small figure, probably on a barrel, and a small cup above.
- [FACT] The same motif crowns a [whistle glass from the Low Countries](https://www.fligny-haute-epoque.com/objet/verre-a-sifflet/), "first third of the 17th century", sold in Saint-Étienne in 2022: a child Bacchus astride a barrel, raising a glass. It is not the same model.
- [FACT] Glass and mount may differ in age: on an [Antwerp glass](https://collections.vam.ac.uk/item/O4711) of about 1570, the mount "was added to the glass after 1904".
- [NEGATIVE FACT] No mention of a St Leger glass was found, including in Carrigan's four volumes.

> [!NOTE]
> [HYPOTHESIS] The "15th/16th century" date looks too early: no object of this type that was read predates about 1570. Nothing links the glass to Tullaghanbrogue. To ask for: the text of the book, the label stuck on the glass, the hallmarks.

### The papers left in Dublin, and Edmond the physician found

Discovery, Correction · Files: EXIL.md §3.22 (and §3.0, §3.18), SOURCES.md, notes/2026-10-12-demandes-copies.md, fouille/rapports/2026-12-15-X0 to X3

- [NEGATIVE FACT] No catalogue entry read at the National Library of Ireland reports Jean-Bertin's original papers. In 1811 the Office [declares only registers and rolls](https://archive.org/details/op1243096-1001/page/n72/mode/1up).
- [FACT, catalogue entry] The Office diary for 1777 to 1799 survives: [GO MS 353](https://catalogue.nli.ie/Record/vtls000580209), not digitised. [HYPOTHESIS] It may name Jean-Bertin's papers.
- [FACT] Facing the 1783 pedigree is a pencil tree new to this file: "John St Leger / killed at Aughrim", his sons William and Peter, then Peter "of Waterford" ([GO MS 165](https://catalogue.nli.ie/Record/vtls000530399), p. 378). [STRONG HYPOTHESIS] This is John of Johnrothstown.
- [FACT] Edmond Saint-Léger, an Irish physician, commissioner to Saint-Domingue in 1791, held at the Conciergerie, was [acquitted on 8 January 1794](https://archive.org/details/marieantoinette02campgoog/page/n213/mode/1up).
- [FACT] Jean-Edmond, son of Edmond, was baptised in Paris on 14 August 1780, served in the Irish Legion and died in Paris on 18 June 1834 ([Léonore database](https://www.leonore.archives-nationales.culture.gouv.fr/ui/notice/335425)). The family's dates are correct.
- Correction: the decree of 21 June 1783 also orders Jean-Bertin to be entered "sur le Catalogue des Nobles du Royaume" (in the Catalogue of the Nobles of the Kingdom), a sentence left out of the first transcription. Hawkins's English original and the letter of 26 February 1783 have not been located.

> [!NOTE]
> [STRONG HYPOTHESIS] Edmond is the physician Jean-Bertin accuses in 1784. But the letter calls his family "étrangère" (unrelated), while the family papers make him a cousin: the kinship with the Mayo branch remains to be proved. To be requested: GO MS 353 in Dublin, and W 308, file 401, at the Archives nationales.

### Report no. 28 to the father: the Dublin papers and Edmond the physician

New document, Discovery · Files: notes/2026-12-15-dublin-et-edmond.md, EXIL.md §3.22, SOURCES.md

- Six pages: the papers kept by Hawkins, the pencil tree of Aughrim, Edmond's life compared with the family papers, his son Jean-Edmond, and the end of the 1783 decree missing from report no. 27.
- [FACT] Tobago: on 17 February 1791 the Assembly clears Edmond and [restores him to his posts](https://archive.org/details/rimpressiondela18univgoog/page/n439/mode/1up).
- [FACT] At the Conciergerie, "M. de Saint-Léger, l'Américain" drinks what was left in Marie-Antoinette's glass of water, according to the servant [Rosalie Lamorlière](https://archive.org/details/marieantoinette02campgoog/page/n213/mode/1up).
- Two books added to the list of sources: the *Réimpression de l'ancien Moniteur* (vol. VII) and Campardon's *Marie-Antoinette à la Conciergerie* (1863). The passages quoted were read on the page images.
- Two questions to the father: where does Edmond's link to County Mayo come from? Are the notes of his meetings with Jean-Bertin dated?

> [!NOTE]
> The PDF contains a page from the National Library of Ireland and a record from the Archives nationales: it stays on the Desktop, outside the public repository. Not sent yet.
