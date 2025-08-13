---
date: Januar 2023
title: "![arc42](media/image1.png){width=\"2.6666666666666665in\" height=\"1.3333333333333333in\"} Template"
---

# 

**Über arc42**

arc42, das Template zur Dokumentation von Software- und Systemarchitekturen.

Template Version 8.2 DE. (basiert auf AsciiDoc Version), Januar 2023

Created, maintained and © by Dr. Peter Hruschka, Dr. Gernot Starke and contributors. Siehe <https://arc42.org>.

Diese Version des Templates enthält Hilfen und Erläuterungen. Sie dient der Einarbeitung in arc42 sowie dem Verständnis der Konzepte. Für die Dokumentation eigener System verwenden Sie besser die *plain* Version.

# 1. Einführung und Ziele

## Projektname

**FreshLens** -- Federated Food Freshness Detection

## 1.1 Motivation

Jährlich werden weltweit über **1 Milliarde Tonnen Lebensmittel** verschwendet. Ein erheblicher Anteil davon entsteht, weil Verbraucher:innen unsicher sind, ob ein Lebensmittel noch genießbar ist. Aus Vorsicht wird es entsorgt -- selbst wenn es noch essbar wäre.

Gleichzeitig steigt das Bewusstsein für Nachhaltigkeit, Ressourcenschonung und CO₂-Reduktion.

Die Herausforderung: Eine Lösung bereitzustellen, die **verlässlich**, **einfach** und **datenschutzfreundlich** den Frischezustand erkennt -- ohne dass private Bilder sensibler Haushaltsinhalte in externe Clouds hochgeladen werden müssen.

## 1.2 Vision

FreshLens ermöglicht es Nutzer:innen, durch ein **einfaches Foto** den Frischegrad von Lebensmitteln zu bestimmen.

Mithilfe von **Federated Learning** lernt das System aus den Erfahrungen aller Nutzer:innen, ohne dass Rohbilder das Gerät verlassen.

Die Lösung ist so konzipiert, dass sie auf Smartphones, Tablets oder im Browser funktioniert, mit minimalem Bedienaufwand und maximalem Datenschutz.

## 1.3 Ziele

**Primäre Ziele (Hackathon-MVP)**

1.  **Lebensmittelerkennung per Foto** -- Klassifikation in *frisch*, *grenzwertig* oder *verdorben*.

2.  **Datenschutzfreundliche Modellverbesserung** -- Training ausschließlich lokal, Übermittlung nur von Modell-Updates (keine Bilder).

3.  **Einfache Bedienbarkeit** -- „Ein Foto -- eine Antwort"; keine komplizierten Formulare oder Konfigurationen.

4.  **Schnelle Rückmeldung** -- Ergebnisanzeige innerhalb von max. 3 Sekunden (Inference).

5.  **Federated-Learning-Demo** -- Simulation mehrerer Clients und Aggregation im Hackathon-Setup.

**Sekundäre Ziele (optional, wenn Zeit im Hackathon)**

6.  **Explainable AI** -- Markierung der Bildbereiche, die zur Entscheidung beigetragen haben (Heatmap).

7.  **Tipps zur Vermeidung von Verschwendung** -- Rezeptideen oder Lagerungshinweise bei *grenzwertig*.

8.  **Gamification** -- Punkte oder CO₂-Einsparungsanzeige zur Nutzerbindung.

9.  **Offline-Funktionalität** -- Klassifikation auch ohne Internet möglich.

10. **Skalierbarkeit** -- Architektur so gestalten, dass sie in Cloud-Umgebungen für tausende Nutzer:innen skaliert werden kann.

**Geschäftliche Ziele:**

11. **Gesellschaftlicher Impact:** Verringerung von Lebensmittelabfällen → CO₂-Einsparungen und Kostenreduktion.

12. **Marktpotenzial:** Niederschwelliger Zugang für Endnutzer:innen (App-Download, sofortige Nutzung ohne Registrierungspflicht).

13. **Technologieführerschaft:** Demonstration von Federated Learning in einem alltagsrelevanten, leicht verständlichen Use-Case.

14. **Partnerschaftspotenzial:** Anschlussfähigkeit an NGOs, Supermärkte, Lieferdienste, Nachhaltigkeitsinitiativen.

15. **Skalierbarkeit:** Internationale Ausweitung bei gleichbleibend hohem Datenschutzstandard.

## 1.4 Nicht-Ziele (Explizite Abgrenzung)

- Vollständige Lebensmittel-Datenbank für alle denkbaren Produkte (nur ausgewählte Kategorien für Hackathon).

- Hochpräzise Qualitätsanalyse auf molekularer Basis (kein Labor-Ersatz, nur visuelle Erkennung).

- Integration mit Kassensystemen oder Smart-Kühlschränken (mögliche spätere Erweiterung).

- Vollautomatische Lagerbestandsverwaltung (mögliche spätere Erweiterung).

## 1.5 Erfolgsfaktoren für das Hackathon-Projekt

- **Storytelling-Faktor** -- Anschauliche Demo, die Jury sofort versteht („Wir sparen Essen -- und eure Daten bleiben privat").

- **Technische Glaubwürdigkeit** -- Funktionierendes End-to-End-System, das sowohl lokale Inferenz als auch FL-Aggregation zeigt.

- **Visuelle Darstellung** -- Klare UI mit Ergebnisanzeige, Fortschrittsanzeige des Modells, evtl. Heatmaps.

- **Nutzerzentrierung** -- Minimaler Aufwand für Endnutzer:innen, maximaler Nutzen.

- **Nachhaltigkeitsbezug** -- Messbarer ökologischer Effekt als Impact-Argument.

## Aufgabenstellung

**Kurzbeschreibung**

Das Projekt **FreshLens -- Federated Food Freshness Detection** soll eine leicht nutzbare Anwendung bereitstellen, mit der Privatpersonen den Frischezustand von Lebensmitteln durch ein einziges Foto ermitteln können.

Das System kombiniert **Computer Vision** und **Federated Learning (FL)**, um die Erkennungsmodelle durch die Erfahrungen aller Nutzer:innen stetig zu verbessern -- ohne dass Rohbilder das jeweilige Endgerät verlassen.

Der Fokus des Hackathon-MVPs liegt auf einer **funktionierenden End-to-End-Demo**, die sowohl **lokale Inferenz** als auch **FL-Aggregation** simuliert und in einer klaren Benutzeroberfläche präsentiert wird.

**Treibende Kräfte**

- **Ökologische Motivation:** Reduktion von Lebensmittelabfällen → CO₂-Einsparung und Ressourcenschonung.

- **Technologische Innovation:** Demonstration von Federated Learning in einem alltagsnahen Use-Case.

- **Datenschutz:** Vermeidung jeglicher Übertragung sensibler Haushaltsbilder in zentrale Clouds.

- **Nutzerfreundlichkeit:** Niederschwellige Bedienung -- „Foto aufnehmen, Antwort erhalten".

- **Hackathon-Mehrwert:** Hoher „Storytelling-Faktor" für Jury und Publikum.

**Fachliche Kernaufgabe**

1.  **Lebensmittelerkennung** -- Klassifikation in *frisch*, *grenzwertig* oder *verdorben* anhand eines Smartphone- oder Webkamera-Fotos.

2.  **Lokale Modellanpassung** -- Kurzes, on-device Training anhand der Nutzerinteraktion (z. B. Bestätigung/Korrektur des Ergebnisses).

3.  **FL-Aggregation** -- Serverseitige Zusammenführung von Modell-Updates mehrerer Clients zur globalen Modellverbesserung.

4.  **Ergebnisanzeige** -- Sofortige visuelle Rückmeldung inkl. optionaler Heatmap zur Erklärbarkeit.

5.  **Simulation** -- Demonstration des FL-Prozesses im Hackathon über mehrere simulierte Clients.

**Abgrenzung**

- Keine vollständige Abdeckung aller Lebensmitteltypen -- Fokus auf eine begrenzte, im Hackathon realistisch umsetzbare Auswahl (z. B. Obst und Gemüse).

- Keine chemisch/biologisch fundierte Qualitätsanalyse -- ausschließlich visuelle Beurteilung.

- Keine Integration mit Kassensystemen, Smart-Kühlschränken oder Lieferdiensten im MVP.

**Form**

- **Umsetzung:** Web-App oder Mobile-App mit einfacher UI, FL-Server (lokal oder in der Cloud), vordefinierter Bilddatensatz für das initiale Modell.

- **Technologie-Stack (geplant):**

  - Frontend/UI: Streamlit oder Flutter (je nach Teamressourcen)

  - CV/ML: PyTorch oder TensorFlow + Transfer Learning

  - FL: Flower oder TensorFlow Federated

  - Backend: Python-Server mit Aggregationslogik

  - Optionale Explainable AI: Grad-CAM oder ähnliche Methoden

- **Referenz zu Zielen:** Primäre und sekundäre Ziele gemäß Abschnitt 1.3.

**Verweis auf Anforderungsdokumente**

- **Kapitel 1 -- Einführung und Ziele** (dieses Dokument)

- **Hackathon-Checkliste & MVP-Definition** (separate Datei, Version 0.1, Ablageort: /docs/hackathon_mvp.md)

- **Modell- und Datensatzbeschreibung** (in Vorbereitung, Stand: Hackathon-Start).

## Qualitätsziele

Die folgenden Qualitätsziele beschreiben den angestrebten Zustand von **FreshLens** im Hackathon-MVP und bilden die Basis für die Architektur- und Implementierungsentscheidungen.

Sie sind priorisiert (🟢 hoch, 🟡 mittel, 🟠 niedrig) und soweit möglich mit **Konkretisierungen** versehen, um die Überprüfbarkeit zu gewährleisten.

![](media/image2.emf)

## Stakeholder

  -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Rolle**                                                      **Kontakt**                                                                      **Erwartungshaltung**
  -------------------------------------------------------------- -------------------------------------------------------------------------------- -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Endnutzer:innen (Privatpersonen)**                           Hackathon-Testpersonen, spätere App-Nutzer:innen                                 \- Einfache, intuitive Bedienung („One-Click")- Schnelle und verlässliche Frischeerkennung- Datenschutz: keine Weitergabe privater Bilder- Optionaler Mehrwert wie Tipps, Rezepte oder CO₂-Anzeige

  **Hackathon-Jury**                                             Offizielle Jurymitglieder                                                        \- Klare Problemdefinition und Impact-Story- Sichtbare technische Innovation (Federated Learning im Einsatz)- Funktionierende End-to-End-Demo mit nachvollziehbarem Ablauf- Gute Präsentation und dokumentierte Architektur

  **Hackathon-Organisatoren**                                    Devpost / KIRO-Team                                                              \- Vollständige und rechtzeitig eingereichte Submission- Technisch lauffähige Demo- Einhaltung der Hackathon-Regeln und -Kriterien

  **Entwicklungsteam**                                           Projektteam FreshLens                                                            \- Klare Architektur mit modularen Schnittstellen- Saubere Trennung von UI, Logik, Services und Datenhaltung- Eindeutige Dokumentation für schnelle Weiterentwicklung- Schnelle Integration neuer Modelle oder Funktionen

  **Datenschutzbeauftragte**                                     Im Hackathon: Entwicklungsteam selbst, später ggf. externe DSB                   \- DSGVO-konforme Verarbeitung- Keine Speicherung oder Weitergabe personenbezogener Daten- Nachvollziehbare Dokumentation der Datenschutzmaßnahmen

  **Partnerorganisationen (NGOs, Nachhaltigkeitsinitiativen)**   Potenzielle Pilotpartner                                                         \- Niedrige Eintrittshürde für Beteiligung (kein technisches Setup notwendig)- Messbare Nachhaltigkeitseffekte- Positive Öffentlichkeitswirkung

  **Technologie-Partner**                                        Anbieter von FL-Frameworks (z. B. Flower), Modell-Hosting, Cloud-Infrastruktur   \- Klare API- und Integrationspunkte- Dokumentation der Systemarchitektur und -anforderungen- Potenzielle Referenzanwendung für deren Technologien

  **Marketing & Kommunikation**                                  Teammitglieder oder externe PR                                                   \- Prägnante Botschaften und visuelle Materialien- Storytelling mit messbarem Impact (z. B. eingesparte Lebensmittel in kg)

  **Open-Source-Community**                                      Entwickler:innen, die das Projekt forken oder erweitern wollen                   \- Vollständige, verständliche Entwicklerdokumentation- Klarer Beitragspfad (Contribution Guidelines)- Modul- und API-Übersicht

  **Investoren / Fördergeber**                                   Potenzielle Unterstützer nach dem Hackathon                                      \- Nachweisbarer Marktbedarf- Skalierbare technische Architektur- Roadmap für Weiterentwicklung und Monetarisierung

  **Regulierungsbehörden**                                       Falls später im Handel oder in der Lebensmittelbranche eingesetzt                \- Nachweis der Einhaltung gesetzlicher Standards- Transparenz in Bezug auf Datenquellen und Modellentscheidungen
  -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Randbedingungen

  --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Kategorie**               **Randbedingung**                                        **Erläuterung**
  --------------------------- -------------------------------------------------------- -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Technisch**               **Nur Open-Source-Komponenten im MVP**                   Im Hackathon dürfen nur frei verfügbare Frameworks, Bibliotheken und Modelle eingesetzt werden, um Lizenzkonflikte zu vermeiden (z. B. Flower für FL, PyTorch/TensorFlow, Grad-CAM, Streamlit).

                              **Laufzeitumgebung begrenzt**                            MVP muss auf handelsüblichen Laptops oder Standard-Smartphones lauffähig sein (kein High-End-Cluster nötig).

                              **Modellgröße ≤ 100 MB**                                 Um schnelle Downloads, geringe Speicherbelastung und mobile Nutzung zu gewährleisten.

                              **Lokale Inferenz als Pflicht**                          Frischeerkennung muss auch offline (ohne Internet) funktionieren, damit FL-Ausfall nicht den Kernnutzen blockiert.

                              **Federated Learning Simulation**                        Da im Hackathon nicht genug reale Endgeräte verfügbar sind, erfolgt FL-Demonstration über simulierte Clients auf einer oder wenigen Maschinen.

                              **Kompatibilität mit Docker**                            Architektur muss containerisierbar sein, um nach dem Hackathon leicht auf Cloud- oder Testumgebungen deployt werden zu können.

                              **Minimale Hardwareabhängigkeit**                        GPU-Nutzung optional; bei fehlender GPU muss ein CPU-Fallback nutzbar sein (auch wenn langsamer).

                              **Modulare Architektur (UI / Logic / Service / Data)**   Muss strikt eingehalten werden, um schnelle Anpassungen während des Hackathons zu ermöglichen.

  **Organisatorisch**         **Feste Hackathon-Deadline**                             Submission muss vor einer fixen Uhrzeit auf Devpost hochgeladen sein; alle Präsentationsmaterialien müssen zu diesem Zeitpunkt fertig sein.

                              **Teamgröße begrenzt**                                   Entwicklungsteam besteht aus wenigen Personen → Fokus auf MVP statt Vollversion.

                              **Zeitbudget**                                           Entwicklung + Test + Video-Produktion müssen in wenigen Tagen abgeschlossen sein.

                              **Demo-Fokus**                                           Präsentation muss live oder als Video zuverlässig funktionieren, auch wenn einzelne Features noch unvollständig sind.

                              **Dokumentationspflicht**                                Für Jury und spätere Nutzung ist eine klare, knappe technische Dokumentation zu erstellen (Devpost + internes Repo).

  **Rechtlich / Politisch**   **DSGVO-Konformität**                                    Keine Speicherung oder Verarbeitung personenbezogener Daten auf Servern; Rohbilder verbleiben immer lokal.

                              **Transparente Datenschutzkommunikation**                In der App muss klar ersichtlich sein, wie Daten verarbeitet werden, inkl. Opt-in/Opt-out für FL-Training.

                              **Keine markenrechtlich geschützten Assets**             Bilder, Icons, UI-Elemente müssen entweder selbst erstellt oder unter freier Lizenz nutzbar sein.

                              **Ethische Standards für KI**                            Klassifikationsmodelle dürfen keine diskriminierenden Muster enthalten (z. B. bei Lebensmitteln aus verschiedenen Kulturen).

                              **Open-Source-Lizenz**                                   Der Hackathon-MVP wird unter einer offenen Lizenz veröffentlicht, um Forks und Weiterentwicklung zu ermöglichen (z. B. MIT oder Apache 2.0).
  --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Kontextabgrenzung

**Inhalt**

Die Kontextabgrenzung grenzt das System gegen alle Kommunikationspartner (Nachbarsysteme und Benutzerrollen) ab. Sie legt damit die externen Schnittstellen fest und zeigt damit auch die Verantwortlichkeit (scope) Ihres Systems: Welche Verantwortung trägt das System und welche Verantwortung übernehmen die Nachbarsysteme?

Differenzieren Sie fachlichen (Ein- und Ausgaben) und technischen Kontext (Kanäle, Protokolle, Hardware), falls nötig.

**Motivation**

Die fachlichen und technischen Schnittstellen zur Kommunikation gehören zu den kritischsten Aspekten eines Systems. Stellen Sie sicher, dass Sie diese komplett verstanden haben.

**Form**

Verschiedene Optionen:

- Diverse Kontextdiagramme

- Listen von Kommunikationsbeziehungen mit deren Schnittstellen

Siehe [Kontextabgrenzung](https://docs.arc42.org/section-3/) in der online-Dokumentation (auf Englisch!).

## Fachlicher Kontext

**6.1 Fachlicher Kontext (Blackbox-Sicht)**

**Kurzbeschreibung:**

FreshLens nimmt **ein Lebensmittel-Foto** entgegen, liefert **eine Klassifikation** (*frisch / grenzwertig / verdorben*), optional **Confidence & Heatmap**, und sammelt **Feedback/Korrekturen**. Für die Modellverbesserung sendet der Client **federated Updates** (keine Bilder) an einen **FL‑Aggregator**, der diese **aggregiert** und ein **neues globales Modell** bereitstellt.

**6.1.1 Kontextdiagramm (fachlich, textuell)**

![](media/image3.png){width="5.620004374453194in" height="3.1212948381452317in"}

\[Endnutzer:in\]

\| Foto, Feedback, Opt-in/out

v

\[FreshLens-App (Client)\] \<\-\-\-\-\-\-\-\-\-\-\-\-\-\-\-\-\-\-\-\-\-\-\-\-\-\-\-\-\--+

\| Klassifikation, Confidence, Heatmap, Tipps \|

+\-\-\-- federierte Updates (ohne Bilder) \-\-\-\-\-\-\-\-\-\-\-\-\--\>\|

v

\[FL-Aggregator\]

\|

Globales Modell, Metriken, Schema-Patches

v

\[Modell-/Schema-Registry\]

Optionale Nachbarsysteme:

\[Tipps/Rezepte-Service\] \<-\> \[FreshLens-App\] (Eingabe: Klasse/Zustand; Ausgabe: Tipps)

\[CO₂-Rechner\] \<-\> \[FreshLens-App\] (Eingabe: Kategorie/Menge; Ausgabe: CO₂-Äquivalent)

**6.1.2 Kommunikationsbeziehungen (fachlich)**

  --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Kommunikationsbeziehung**                               **Fachliche Eingaben an FreshLens**                                                                                                                                                  **Fachliche Ausgaben von FreshLens**
  --------------------------------------------------------- ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ ---------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Endnutzer:in → FreshLens-App (Client)**                 Lebensmittel-Foto; optional Kategorie-Hinweis; Feedback/Korrektur („stimmt / stimmt nicht"); Opt-in/Opt-out Federated Learning; Zustimmung Datenschutz-Kurzinfo                      Klassifikation (*frisch / grenzwertig / verdorben*); Confidence-Score; optional Heatmap; kurze Begründung/Erklärung; optional Tipps/Rezepte; optional CO₂-Schätzung

  **FreshLens-App → FL-Aggregator**                         **Federated Updates** (Modellgewichte/Gradienten, aggregierbare Trainingsmetriken -- aber **keine Bilder, keine Rohdaten**); optional Schema-Kandidaten (nur Schlüssel/Typ-Zähler)   Aggregiertes **globales Modell**; Rundenzähler & globale Metriken; optionale Schema-Patches (neue optionale Felder)

  **FL-Aggregator → Modell-/Schema-Registry**               Neue Modellversion (Artefakt + Metadaten); neue Schema-Version (pald_schema, falls genutzt)                                                                                          Abruf aktuell freigegebener Modell-/Schema-Versionen

  **FreshLens-App ↔ Tipps/Rezepte-Service (optional)**      Lebensmittelklasse + Zustand (*grenzwertig*)                                                                                                                                         Lagerungs- oder Verwertungstipps, einfache Rezepte

  **FreshLens-App ↔ CO₂-Rechner (optional)**                Lebensmittelklasse, geschätzte Menge                                                                                                                                                 CO₂‑Einsparungs‑Schätzung (Info-Text oder Zahl)

  **Entwicklungsteam/Jury ↔ System (außerhalb Laufzeit)**   Devpost-Inhalte, Doku, Video (kein Laufzeitfluss)                                                                                                                                    Präsentation/Artefakte (kein Laufzeitfluss)
  --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

**Hinweis:** Für den Hackathon ist es zulässig, Tipps/Rezepte und CO₂‑Rechner als **statische Tabellen/Heuristiken** in der App zu hinterlegen (kein externer Dienst nötig).

## Technischer Kontext

### Technische Schnittstellen (Kanäle, Protokolle, Medien)

  ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Kanal / Schnittstelle**               **Richtung**          **Protokoll/Medium**              **Formate (Payload)**                                                    **Zweck / Bemerkung**
  --------------------------------------- --------------------- --------------------------------- ------------------------------------------------------------------------ --------------------------------------------------------------------------
  **Kamera-/Datei-Import → Client**       Nutzergerät → App     OS-Kamera/Dateidialog             JPEG/PNG (lokal)                                                         Fotoaufnahme/-upload; **verlassen das Gerät nicht**

  **Klassifikation (lokal)**              intern                In‑Process (on‑device)            Tensor/NDArray im RAM                                                    On‑device Inferenz, kein Netz erforderlich

  **Client ↔ FL-Aggregator**              bidirektional         HTTPS (REST/gRPC)                 Binär (weights/gradients), JSON (Metriken, Rundeninfo), evtl. Protobuf   Senden von Updates; Empfangen globaler Modelle/Metriken; **TLS Pflicht**

  **Aggregator ↔ Modell-Registry**        bidirektional         Filesystem / S3 (MinIO) / HTTPS   Modellartefakte (z. B. .pt/.onnx), JSON (Metadaten)                      Versionierung, Abruf/Bereitstellung globaler Modelle

  **Client ↔ Tipps/Rezepte (optional)**   bidirektional         HTTPS (REST)                      JSON (Klasse/Zustand → Textliste)                                        Kann durch lokale Tabellen ersetzt werden

  **Client ↔ CO₂‑Rechner (optional)**     bidirektional         HTTPS (REST)                      JSON (Kategorie/Menge → Zahl/Text)                                       Kann lokal heuristisch geschehen

  **Telemetry (privacy-preserving)**      Client → Aggregator   HTTPS                             JSON (aggregierte KPIs, keine PII)                                       Optional für Demo-Dashboards

  **Crash-/Error‑Logs**                   Client → Aggregator   HTTPS                             JSON (Fehlercodes, Stacktraces ohne PII)                                 Optional; Entwicklungszwecke
  ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

### Mapping: fachliche ↔ technische Schnittstellen

  ------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Fachliche Info**                      **Technischer Kanal**                **Format**                                     **Verantwortlich**
  --------------------------------------- ------------------------------------ ---------------------------------------------- --------------------------------------------
  Foto des Lebensmittels                  Kamera/Dateidialog (lokal)           JPEG/PNG                                       **Client (FreshLens-App)**

  Klassifikation / Confidence / Heatmap   In‑Process Rendering + UI            Tensor/NDArray → PNG/Canvas, JSON für Werte    **Client**

  Nutzer-Feedback/Korrektur               UI‑Event → lokale Logik              JSON (Label/Bestätigung)                       **Client**

  Federated Update (kein Bild)            Client → Aggregator (HTTPS/gRPC)     Gewichte/Gradienten (binär), Metriken (JSON)   **Client** sendet, **Aggregator** empfängt

  Globales Modell                         Aggregator → Client (HTTPS/gRPC)     Modellartefakt (.pt, .onnx, o. ä.)             **Aggregator** sendet, **Client** empfängt

  Rundenergebnisse/Metriken               Aggregator → Client                  JSON                                           **Aggregator**

  Schema‑Patch (optional)                 Aggregator → Client                  JSON (neue optionale Felder)                   **Aggregator**

  Tipps/Rezepte (optional)                Client ↔ Dienst (HTTPS) oder lokal   JSON / lokaler Lookup                          **Client**, optional externer Dienst

  CO₂‑Schätzung (optional)                Client ↔ Dienst (HTTPS) oder lokal   JSON / lokaler Lookup                          **Client**, optional externer Dienst
  ------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## 6.3 Verantwortlichkeiten (Scope)

  ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Bereich**              **FreshLens (im Scope)**                                                                            **Nachbarsysteme (out of scope)**
  ------------------------ --------------------------------------------------------------------------------------------------- ----------------------------------------------------------------------------------------
  **Datenerfassung**       UI zum Foto-Upload; Bildvorverarbeitung lokal                                                       Kameratreiber/OS

  **Inferenz**             On‑device Klassifikation; Confidence; Heatmap-Berechnung                                            ---

  **Feedback**             UI für „stimmt/stimmt nicht"; lokale Speicherung; Nutzung fürs lokale Feintuning                    ---

  **Federated Learning**   Client‑Updates erzeugen/senden; Abruf globaler Modelle; einfache Trainingsplanung auf Clientseite   **Aggregator**: sichere Aggregation, Modellversionierung; **Registry**: Artefaktablage

  **Datenschutz**          Keine Rohbild-Übertragung; Opt‑in/out; Datenschutz‑Hinweise in der App                              Rechtliche Rahmenwerke, externe Audits

  **Tipps/Rezepte**        Integration (lokal oder API); Anzeige in UI                                                         Inhaltliche Kuratierung externer Dienste

  **CO₂‑Schätzung**        Einfache Heuristik/Lookup oder API-Anbindung                                                        Exakte Lebenszyklus-Analysen (LCA)

  **Betrieb**              Demo‑Setup (lokal/Container) für Hackathon; Logs ohne PII                                           Cloud‑Infrastruktur, Monitoring‑Plattformen, DDoS‑Schutz

  **Entwicklung/Doku**     Devpost‑Texte, Architecture‑Doc, README, Demo‑Video                                                 Devpost‑Plattform selbst, Jurierungsprozess
  ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## 6.4 Annahmen & Abgrenzungen (für den Hackathon)

- **Fotos bleiben lokal.** Es gibt **keine** Server‑Schnittstelle für Bild‑Upload.

- **FL‑Demo via Simulation.** Mehrere Client‑Instanzen werden auf einem oder wenigen Geräten simuliert.

- **Offline first.** Klassifikation funktioniert ohne Netzwerk; FL nur bei Verbindung.

- **Optionale Dienste** (Tipps/Rezepte, CO₂) können **statisch** implementiert werden, um Abhängigkeiten zu minimieren.

- **Modellformate.** Ein vortrainiertes, kompaktes CV‑Modell (z. B. ONNX/PT, ≤100 MB) wird verwendet; Quantisierung erlaubt.

- **Keine PII.** Weder Server noch Aggregator speichern personenbezogene Daten; Telemetrie ist optional und strikt PII‑frei.

# Lösungsstrategie

## 7.1 Architekturleitlinien (Guiding Principles)

- **Privacy‑by‑Design & FL‑first**: Rohbilder verlassen nie das Endgerät (Q2). Federated Learning (FL) ist Standardpfad, nicht Add‑on.

- **„One‑Click"-UX**: Minimale Interaktion, schnelle Rückmeldung (Q1, Q4).

- **Strikte Schichten**: UI ↔ Logic ↔ Service ↔ Data, klare Schnittstellen (Q5).

- **Edge‑Inferenz**: Ergebnis lokal, FL asynchron (Q4, Q7).

- **Messbar & erklärbar**: Accuracy-, Latenz‑ und Heatmap‑Metriken sichtbar (Q3, Q8).

- **Container‑ & Cloud‑ready**: Alles dockerisierbar, aber Hackathon‑Demo läuft lokal (Q6, Randbed.).

## 7.2 Technologieentscheidungen (What & Why)

**UI/Frontend**

- **Entscheidung:** Streamlit für MVP (Web, schnell prototypisierbar).

- **Begründung:** Minimale Reibung im Hackathon, gute Demo‑Tauglichkeit (Q1).

- **Alternativen:** React/Next.js, Flutter/React Native.

- **Konsequenz:** Weniger Kontrolle über komplexes Mobile‑UI -- akzeptabel für MVP.

**CV/ML‑Stack**

- **Entscheidung:** PyTorch + TorchVision (Training/Feintuning), Export nach **ONNX** für leichte Edge‑Inferenz.

- **Begründung:** Schnelles Transfer‑Learning, breites Ökosystem, ONNX‑Runtime performant (Q4, Q5).

- **Alternativen:** TensorFlow/TFLite.

- **Konsequenz:** Ein ONNX‑Export‑Schritt mehr; dafür sehr portable Inferenz.

**Federated Learning**

- **Entscheidung:** **Flower (FLwr)** als FL‑Framework (Client/Server), Aggregation **FedAvg**.

- **Begründung:** Einfache API, gute Demos, rasch simulierbar (Q6, Randbed.).

- **Alternativen:** TensorFlow Federated, PySyft.

- **Konsequenz:** Erstes Ziel: Demo‑Tauglichkeit; Secure Aggregation optional.

**Explainable AI**

- **Entscheidung:** **Grad‑CAM** (oder Grad‑CAM++) auf Edge‑Inferenz.

- **Begründung:** De‑facto‑Standard, anschauliche Heatmaps (Q8).

- **Alternativen:** Occlusion, LIME/SHAP (langsamer/überdimensioniert).

- **Konsequenz:** Zusätzlicher Compute; optional per Toggle.

**Modellkompression**

- **Entscheidung:** **Post‑Training‑Quantisierung (INT8)** + ggf. Pruning.

- **Begründung:** Ziel **≤ 100 MB**, schnellere Inferenz (Q4).

- **Alternativen:** QAT (aufwändiger).

- **Konsequenz:** Leichter Accuracy‑Trade‑off; durch FL kompensierbar.

**Artefakt‑/Model‑Registry**

- **Entscheidung:** Datei‑/S3‑kompatible Ablage (lokal, optional **MinIO**).

- **Begründung:** Einfache Versionierung, Cloud‑Pfad offen (Q6).

- **Alternativen:** MLflow Model Registry.

- **Konsequenz:** Manuelles, aber leichtgewichtiges Versioning im MVP.

**Deployment**

- **Entscheidung:** Docker‑Compose Profile: client, aggregator, registry.

- **Begründung:** Klarer Demo‑Pfad + Cloud‑Readiness (Q6).

- **Konsequenz:** GPU optional; CPU‑Fallback aktiviert.

## 7.3 Top‑Level‑Zerlegung & Muster

- **Schichtenmuster**:

  - **UI‑Layer (Streamlit)**: Aufnahme/Upload, Ergebnisanzeige, Heatmaps, Opt‑in/out.

  - **Logic‑Layer**: Preprocessing, Inferenz‑Orchestrierung, Feedback‑Handling, Metriken.

  - **Service‑Layer**: FL‑Client (Train/Send/Receive), Model‑IO (ONNX), Explainability, optional Tipps/CO₂‑Service‑Adapter.

  - **Data‑Layer**: Lokaler Cache (Modelle, Metriken, Settings), optional Telemetrie ohne PII.

- **FL‑Server‑Side (Aggregator)**: Aggregation (FedAvg), Metriksammlung, Model‑Registry‑Write.

**Warum:** Trennung steigert Änderbarkeit/Erweiterbarkeit (Q5), Skalierung (Q6) und Robustheit (Q7).

## 7.4 Federated‑Learning‑Design (End‑to‑End)

**Client‑Loop (Edge)**

1.  Nutzer:in macht Foto → **lokale Inferenz** (ONNX).

2.  Optional Feedback („stimmt / stimmt nicht") → lokales Mini‑Feintuning (wenige Schritte, vordef. LR/Epochen).

3.  **Delta‑Berechnung** (Gewichte/Gradienten, ggf. LoRA‑Adapter) → **Senden an Aggregator** (TLS).

4.  **Globales Modell** bei nächster Runde ziehen und **atomar ersetzen** (Rollback‑fähig).

**Server‑Loop (Aggregator)**

1.  Rundenstart → **Client‑Sampling** (z. B. 10--20 %).

2.  **FedAvg** über eingehende Deltas; optional **Gradient Clipping** + **DP‑Rauschen σ** (Q2).

3.  Neue **Modelversion v+1** in Registry speichern; **Metriken** (Accuracy/Val‑Loss) publizieren.

**Sicherheits-/Datenschutzmaßnahmen**

- TLS erzwungen; keine Rohbilder; **nur Deltas/Metriken** (Q2).

- Optional **Secure Aggregation** (Summe ohne Einzel‑Einblick).

- Opt‑in/out steuerbar in UI; Widerruf = sofortiger Stopp von Updates (Q2).

**Warum:** Erfüllt explizit Datenschutz‑/Usability‑/Performance‑Ziele (Q1--Q4).

## 7.5 Daten‑ & Modellstrategie

- **Daten**: Nur **temporäre** Edge‑Zwischenschritte (Tensoren), keine PII‑Persistenz.

- **Formate**: Bilder lokal **JPEG/PNG**; Modelle **ONNX** (Edge), **PT** oder **ONNX** (Server).

- **Klassen**: MVP‑Subset (z. B. Tomate, Banane, Apfel; frisch/grenzwertig/verdorben).

- **Evaluation**: Getrennte **Val/Test‑Splits** für Hackathon‑Datensatz; Reporting in UI (Q3).

- **Versionierung**: model_v{round}.onnx + metrics_v{round}.json.

## 7.6 Sicherheits‑ & Datenschutzstrategie

- **Keine Rohbilder** außerhalb des Geräts (Q2).

- **Minimierung**: Nur nötigste Telemetrie (aggregiert, PII‑frei).

- **Kanal‑Sicherheit**: TLS überall, API‑Token für Aggregator.

- **Rechtliches**: Kurz‑Datenschutzhinweis in der UI; Einwilligung für FL; Widerruf jederzeit (Q2).

- **Protokollierung**: Edge‑Logs lokal; Server‑Logs ohne PII.

## 7.7 Performanz‑ & Ressourcenstrategie

- **Ziele**: Inferenz **≤ 3 s** (95‑Perzentil), Modell **≤ 100 MB**, Aggregation **≤ 10 s** (Hackathon‑Scale) (Q4).

- **Mittel**:

  - ONNX‑Runtime, INT8‑Quantisierung, ggf. Pruning.

  - Resize/Center‑Crop‑Preprocessing (224--256 px).

  - Heatmap asynchron oder on‑demand.

  - FL‑Runden mit **kleiner Batchzahl/Steps** (Edge‑freundlich).

- **Monitoring (Demo)**: Latenz, Accuracy, Runden‑Dauer live im UI.

## 7.8 Skalierungs‑ & Betriebsstrategie

- **Lokal (Hackathon)**: docker compose mit client\*n, aggregator, registry (Dateisystem oder MinIO).

- **Cloud‑ready**: Trennung nach Services; horizontale Skalierung des Aggregators; Artefakte in S3/MinIO (Q6).

- **Rolling Models**: Clients prüfen periodisch latest_version; **atomarer Swap**; Rollback per v-1.

## 7.9 Erweiterbarkeitsstrategie

- **Neue Lebensmittelklassen**: Klassenliste/Labels in config.py; Re‑Train + neue Version ausrollen (Q5).

- **Neues Modell**: Austausch via Model‑Adapter (einheitliche Infer‑API); ONNX bevorzugt (Q5).

- **Anderes FL‑Framework**: Adapter‑Interface FLClient, FLServer (Flower ↔ TFF) (Q5).

- **Optionale Services** (Tipps/CO₂): per Provider‑Interface; lokale Tabellen oder externe API (Q6).

## 7.10 Organisatorische Entscheidungen (Process & QoS)

- **Entwicklung**: Trunk‑based + feature branches; PR‑Pflicht, 2‑Augen‑Review.

- **CI/CD (GitHub Actions)**: Lint (ruff/black), Typing (mypy), Unit‑Tests (pytest), Build von Docker‑Images, ONNX‑Smoke‑Test.

- **Definition of Done**: Tests grün, README aktualisiert, Metriken für letzte Runde dokumentiert, Demo‑Skript aktualisiert.

- **Doku‑Artefakte**: /docs/architecture.md (dieses Arc42‑Doc), /docs/mvp_demo.md, Devpost‑Texte, Pitch‑Skript.

- **Security Hygiene**: .gitignore, keine Secrets im Repo; Beispiel‑ENV (.env.example).

- **Release**: Tag pro Demo‑Stand (v0.1‑hackathon), Assets (Video/Slides) im Release.

## 7.11 Alternativen & Trade‑offs (Kurz)

- **TFLite statt ONNX**: Besser für Android/iOS‑Edge; Wechsel später möglich → ONNX heute schneller für Desktop‑Web‑Demo.

- **React‑Frontend**: Höhere UX‑Qualität; Aufwand \> Nutzen im Hackathon.

- **MLflow Registry**: Komfortabel; Overhead für MVP zu hoch.

- **Secure Aggregation jetzt**: Erhöht Komplexität/Latenz; im MVP optional.

## 7.12 Mapping Entscheidungen ↔ Qualitätsziele

  -----------------------------------------------------------------------
  **Entscheidung**                                       **Q‑Ziele**
  ------------------------------------------------------ ----------------
  Edge‑Inferenz + ONNX + Quantisierung                   Q1, Q3, **Q4**

  Flower + FedAvg + TLS                                  **Q2**, Q6, Q7

  Strikte Schichten + Adapter                            Q5, Q6

  Grad‑CAM optional                                      Q8

  S3/MinIO‑Registry                                      Q6, Q5

  Metrics‑Reporting pro Runde                            **Q3**, Q6
  -----------------------------------------------------------------------

# Bausteinsicht

## Übersichtsdiagramm (textuell)

css

KopierenBearbeiten

\[FreshLens Client (App)\]

├─ UI Layer

│ ├─ Capture/Upload UI

│ ├─ Result & Heatmap View

│ ├─ Feedback & Consent UI

│ └─ Settings (FL Opt-in/out)

├─ Logic Layer

│ ├─ Inference Orchestrator

│ ├─ Pre-/Postprocessing

│ ├─ Feedback Handler

│ ├─ Metrics Collector

│ └─ Explainability Controller

├─ Service Layer

│ ├─ Model Runtime Adapter (ONNXRuntime)

│ ├─ FL Client Adapter (Flower)

│ ├─ Model I/O & Registry Client

│ ├─ Optional Tips/CO₂ Provider Adapter

│ └─ Telemetry (PII-free, optional)

└─ Data Layer

├─ Local Model Cache

├─ Local Settings Store

└─ Temp Tensor/Artifact Store (no raw image upload)

\[FL Aggregator (Server)\]

├─ Client Sampling

├─ FedAvg Aggregator (+ optional DP/Clipping)

├─ Metrics & Rounds

└─ Versioning → \[Model/Schema Registry\]

\[Model/Schema Registry\]

├─ Model Artifacts (e.g., ONNX/PT)

└─ Metadata (version.json, metrics.json)

(Optionale Nachbarsysteme)

\[Tips/Recipes Service\] \[CO₂ Estimator\]

**Begründung der Zerlegung.**

Die Schichtenaufteilung (UI/Logic/Service/Data) isoliert UX, Orchestrierung, Integrationsadapter und Persistenz klar voneinander. Dadurch bleiben **Edge‑Inferenz** (ONNX, quantisiert) und **Federated Learning** (Flower/FedAvg) austauschbar/erweiterbar und erfüllen die Qualitätsziele Performanz, Datenschutz und Erweiterbarkeit. Der FL‑Aggregator und die Registry sind bewusst eigenständige Bausteine, um Rundensteuerung, Modellversionierung und spätere Cloud‑Skalierung zu entkoppeln.

### Enthaltene Bausteine (Blackboxen)

  -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Name**                              **Verantwortung**
  ------------------------------------- -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **UI Layer**                          Aufnahme/Upload, Ergebnisanzeige (inkl. Confidence), Heatmap‑Visualisierung, Feedback („stimmt / stimmt nicht"), Consent/Opt‑in/out, Settings. Streamlit‑basiert im MVP.

  **Logic Layer**                       Orchestriert Pre-/Postprocessing, Inferenzaufrufe, Explainability, Feedback‑Verarbeitung, Metrik‑Erfassung und ruft Services (Model/FL/Registry) auf.

  **Service Layer**                     Adapter zu ONNX‑Runtime (Inferenz), Flower FL‑Client (Train/Send/Receive), Model‑Registry I/O (Lesen/Schreiben von Artefakten), optionale Tips/CO₂‑Adapter, Telemetry (PII‑frei).

  **Data Layer (Client)**               Lokaler Cache für Modellartefakte/Metadaten, Settings, temporäre Tensoren/Heatmaps. **Keine** Rohbild‑Serverübertragung.

  **FL Aggregator (Server)**            Rundenstart, Client Sampling, FedAvg Aggregation (optional DP/Clipping), Publikation von globalen Modellen und Metriken an Registry/Clients.

  **Model/Schema Registry**             Persistente Versionierung von Modellen (z. B. model_v{round}.onnx) und Metriken (metrics_v{round}.json), optional S3/MinIO‑Ablage.

  **Tips/Recipes Service (optional)**   Liefert einfache Lagerungs-/Verwertungstipps; im MVP zulässig als lokaler Lookup statt externer API.

  **CO₂ Estimator (optional)**          Schätzt vermiedene CO₂‑Äquivalente; im MVP ebenfalls als lokaler Lookup möglich.
  -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

### Wichtige Schnittstellen

- **IInferService** (Logic → Service):

- predict(image: np.ndarray) -\> {label: str, confidence: float, heatmap?: np.ndarray} --- nutzt ONNX Runtime, erfüllt ≤3 s Latenz‑Ziel.

- **IExplainabilityService** (Logic → Service):

- grad_cam(tensor: torch.Tensor, label: str) -\> np.ndarray --- optional zuschaltbar, da rechenintensiv.

- **IFLClient** (Logic → Service):

- train_local(feedback_batch) -\> Delta / send_update(delta, round_id) / pull_global(round_id) -\> ModelRef --- TLS‑gesichert, **keine** Rohbilder.

- **IModelRegistry** (Service ↔ Registry):

- get_latest() -\> (artifact_uri, meta) / put(version, artifact, metrics) --- Datei/S3‑kompatibel.

- **ITipsProvider / ICO2Provider** (optional):

- get_tips(class, state) / estimate_co2(class, qty) --- im MVP lokal oder via REST.

## Ebene 2 -- Whitebox ausgewählter Bausteine

### Whitebox: UI Layer

**Zweck/Verantwortung**

Sichtbare Interaktion: Foto aufnehmen/hochladen, Ergebnis/Heatmap anzeigen, Feedback & Consent einholen, Settings/Opt‑in/out.

**Innere Struktur**

- **Capture/Upload View** → Validierung (Dateityp/Dimension), Übergabe an Logic.

- **Result View** → Label (grün/gelb/rot), Confidence, optional Heatmap‑Overlay.

- **Feedback Widget** → „stimmt / stimmt nicht" (+ optional Klasse korrigieren).

- **Consent & Settings** → Datenschutz‑Kurzinfo, FL Opt‑in/out, Offline‑Hinweise.

- **Demo Dashboard** → einfache Metrik‑Kacheln (Latenz, letzte FL‑Runde).

**Schnittstellen**

- Events an Logic: onPhoto(image), onFeedback(label_ok, corrected_label?), onConsent(opt_in).

**Besonderheiten/Qualität**

- Responsiv (Mobile/Desktop), klare Farbsemantik, ≤3 s bis Ergebnisanzeige Ziel.

### Whitebox: Logic Layer

**Zweck/Verantwortung**

Zentrale Orchestrierung von Bildfluss, Inferenz, Explainability, Feedback, FL‑Zyklen, Metriken.

**Innere Struktur**

- **Preprocessing**: Resize/Center‑Crop, Normalisierung.

- **Inference Orchestrator**: ruft IInferService auf; Timeout‑ und Fallback‑Handling.

- **Postprocessing**: Thresholding/Label‑Mapping, Confidence‑Berechnung.

- **Explainability Controller**: optional Grad‑CAM.

- **Feedback Handler**: puffert bestätigte/korrigierte Labels → **Local Fine‑Tune** (kleine Schritte).

- **FL Controller**: erstellt Deltas (LoRA/Weights/Gradients), sendet per IFLClient, zieht globale Versionen.

- **Metrics Collector**: Latenz/Accuracy (lokal), Anzeige für Demo.

**Schnittstellen**

- Ruft Services: infer, grad_cam, train_local, send_update, pull_global, get_latest.

**Qualität**

- Asynchrone Pfade (Explainability, FL) blockieren nicht die Kern‑UX „Foto→Antwort".

### Whitebox: Service Layer

**Zweck/Verantwortung**

Technische Adapter kapseln Frameworks/Protokolle.

**Bausteine**

- **Model Runtime Adapter**: ONNXRuntime/CPU bevorzugt; INT8‑Quantisierung.

- **FL Client Adapter (Flower)**: Teilnahmelogik, Runden‑Handshake, TLS; nur Deltas/Metriken.

- **Model I/O Client**: Download/Cache neuer Versionen; Integrität (Hash).

- **Explainability Adapter**: Grad‑CAM Funktionen.

- **Tips/CO₂ Provider**: optional REST/Lokaltabellen.

**Qualität**

- Austauschbarkeit via Interfaces (TFF statt Flower, anderes Modellformat) ist vorgesehen.

### Whitebox: Data Layer (Client)

**Zweck/Verantwortung**

Lokale, PII‑freie Speicherung.

**Bausteine**

- **Model Cache** (\~/.freshlens/models/... oder App‑Cache)

- **Settings Store** (Consent, Opt‑in/out)

- **Temp Store** (Tensors/Heatmaps) -- flüchtig; kein Rohbild‑Upload!

**Qualität**

- Offline‑first (Inferenz ohne Netz), robuste Fallbacks.

### Whitebox: FL Aggregator (Server)

**Zweck/Verantwortung**

Sichere Aggregation (FedAvg), Versionierung, Metrik‑Publikation.

**Innere Struktur**

- **Client Manager**: Join/Leave, Round‑Sampling.

- **Aggregator**: FedAvg; optional Gradient Clipping & Differential Privacy Noise.

- **Metrics**: Acc/ValLoss je Runde, Teilnehmerzahl.

- **Publisher**: schreibt model_v{round}.onnx + metrics_v{round}.json zur Registry.

**Schnittstellen**

- POST /fl/update (binär Delta + JSON‑Metriken), GET /fl/model/latest, GET /fl/rounds.

**Qualität**

- TLS zwingend; keine Rohdatenannahme.

### Whitebox: Model/Schema Registry

**Zweck/Verantwortung**

Zentrale Artefakt‑ und Metadatenablage (Dateisystem oder S3/MinIO).

**Innere Struktur**

- **Artifact Store**: Binärdateien (ONNX/PT).

- **Metadata Store**: JSON (Version, Zeitstempel, Eval‑Metriken).

- **Retention/GC (später)**: Aufbewahrung/Pruning alter Versionen.

**Schnittstellen**

- GET /models/latest → artifact_uri, meta

- PUT /models/{version} → Upload + metrics.json

## Ebene 3 -- Vertiefungen

### Whitebox: Inference Orchestrator (Logic)

- **Steps**: Validate → Preprocess → Infer (ONNXRuntime) → Postprocess → Emit Result → (optional) Explainability → (optional) Record Metrics.

- **Fehlerfälle**: Unlesbares Bild → klare UI‑Fehlermeldung; Timeout → erneuter Versuch; **nie** App‑Absturz.

### Whitebox: FedAvg Aggregator (Server)

- **RoundStart**(N): sample K Clients → collect deltas → **Aggregate** (∑ wᵢ Δᵢ / ∑ wᵢ) → **Version++** → **Publish** → **Report** (global metrics).

- **Security**: TLS, optionale Secure Aggregation in Zukunft.

## Schnittstellen‑Details (Auszug)

- **Client ↔ Aggregator (HTTPS/gRPC)**

- Payloads: binär (Weights/Gradients/LoRA), JSON (Metriken, RoundInfo). Antworten: globales Modell (Artefakt) + Rundenmetadaten. **Kein** Bildtransfer.

- **Aggregator ↔ Registry (FS/S3/HTTPS)**

- Artefakte (.onnx/.pt), metrics_v{round}.json, version.json.

- **Client intern (InProcess)**

- Tensor/NDArray zwischen Preprocess/Infer/Postprocess/Explainability; UI erhält PNG/Canvas für Heatmap.

## Abhängigkeiten (kurz)

- UI → Logic (Events/DTOs).

- Logic → Services (Interfaces).

- Services → Frameworks (ONNXRuntime, Flower).

- FL Aggregator → Registry (persistente Artefakte).

- Client ↔ Aggregator → Netzwerk (TLS).

## Qualitäts- & Architekturbezug

- **Performanz**: ONNXRuntime + INT8‑Quantisierung; Explainability async/optional. Ziel: Inferenz ≤ 3 s.

- **Datenschutz**: Bilder verbleiben lokal; nur Modell‑Deltas/Metriken übertragen; Opt‑in/out im UI.

- **Erweiterbarkeit**: Adapter für FL‑Framework/Modelle; Registry‑basiertes Versioning.

- **Zuverlässigkeit**: Offline‑First; klare Fehlermeldungen bei schlechten Bildern; Retries für FL‑Updates.

- **Skalierbarkeit**: Aggregator/Registry als getrennte Deployments; Container‑ready; S3/MinIO‑Ablage.

# Laufzeitsicht

Die Laufzeitsicht beschreibt, wie die FreshLens-Bausteine während der Ausführung interagieren.

Die Szenarien sind so gewählt, dass sie zentrale Architekturentscheidungen verdeutlichen (Privacy-by-Design, Federated Learning, Offline-First, asynchrone Erklärbarkeit).

## 8.1 Szenario 1 -- Standardablauf: Foto aufnehmen und klassifizieren

**Mermaid-Diagram:**

sequenceDiagram

autonumber

actor User as Endnutzer:in

participant UI as UI Layer

participant Logic as Logic Layer

participant Pre as Preprocessing

participant Infer as Inference Service (ONNXRuntime)

participant UI2 as UI Layer (Result/Heatmap)

User-\>\>UI: Foto aufnehmen/hochladen

UI-\>\>Logic: onPhoto(image)

Logic-\>\>Pre: Resize/Normalize → tensor

Pre\--\>\>Logic: tensor

Logic-\>\>Infer: predict(tensor)

Infer\--\>\>Logic: label, confidence

Logic\--\>\>UI: Ergebnis (label, confidence)

UI-\>\>UI2: Anzeige (grün/gelb/rot)

alt Heatmap aktiviert (optional, async)

UI2-\>\>Logic: requestHeatmap()

Logic-\>\>Infer: grad-cam(tensor, label)

Infer\--\>\>Logic: heatmap

Logic\--\>\>UI2: heatmap

UI2-\>\>UI2: Overlay Heatmap

end

**Beschreibung:**

Endnutzer:in macht ein Foto eines Lebensmittels, FreshLens klassifiziert es lokal und zeigt Ergebnis inkl. Confidence an.

**Ablauf (Sequenzdiagramm -- textuell):**

1.  **User** → **UI Layer**: *\"Foto aufnehmen/hochladen\"*

2.  **UI Layer** → **Logic Layer**: onPhoto(image)

3.  **Logic Layer** → **Preprocessing**: Resize, Normalisierung → Tensor

4.  **Logic Layer** → **Inference Service (ONNXRuntime)**: predict(tensor)

5.  **ONNXRuntime**: Lokale Inferenz (CPU oder GPU) → Label, Confidence

6.  **Logic Layer**: Postprocessing (Mapping Label → „frisch/...")

7.  **Logic Layer** → **UI Layer**: Ergebnisdaten (Label, Confidence)

8.  **UI Layer**: Darstellung mit Farbcodierung (grün/gelb/rot)

9.  *(optional)* **UI Layer** → **Explainability Service**: Heatmap generieren (asynchron)

10. **UI Layer**: Overlay Heatmap, wenn fertig.

**Architektur-Besonderheiten:**

- Keine Netzverbindung notwendig.

- Erfüllt **QZ Benutzerfreundlichkeit**, **Performanz**, **Datenschutz**.

- Heatmap asynchron, um ≤ 3 s Zielzeit einzuhalten.

## 8.2 Szenario 2 -- Feedback und lokales Feintuning

**Mermaid-Diagram:**

sequenceDiagram

autonumber

actor User as Endnutzer:in

participant UI as UI Layer

participant Logic as Logic Layer

participant FT as Local Trainer

participant Cache as Model Cache

User-\>\>UI: \"stimmt nicht\" (+ korrektes Label)

UI-\>\>Logic: onFeedback(false, corrected_label)

Logic-\>\>FT: add_to_feedback_buffer(sample)

Note right of FT: Mini-Feintuning mit kleinem Batch/Epochen

FT-\>\>Cache: load(model_vX)

FT-\>\>FT: train(few_steps)

FT\--\>\>Cache: save(model_vX_local)

Logic\--\>\>UI: Bestätigung (lokale Verbesserung aktiv)

**Beschreibung:**

User korrigiert eine falsche Klassifikation, Client nutzt Feedback für kurzes lokales Fine-Tuning.

**Ablauf:**

1.  **User** → **UI Layer**: Klick auf „stimmt nicht" + Auswahl korrektes Label.

2.  **UI Layer** → **Logic Layer**: onFeedback(false, corrected_label)

3.  **Logic Layer**: Ergänzt korrigiertes Sample in *Feedback Buffer*.

4.  **Logic Layer** → **Local Trainer**:

    - Lädt letztes Modell aus **Model Cache**

    - Fine-Tune für wenige Epochen mit Feedback Batch

5.  **Local Trainer**: Updated Modellgewichte im Cache.

6.  *(optional)* **Logic Layer** markiert Modell für nächstes FL-Update.

**Architektur-Besonderheiten:**

- Training ist ressourcenlimitiert (z. B. wenige Batches) → auch auf schwachen Geräten möglich.

- Feedback wird nur lokal gespeichert, kein Rohbild verlässt das Gerät.

- Erhöht **Erkennungsgenauigkeit** langfristig über FL.

## 8.3 Szenario 3 -- Federated Learning Runde (Online)

**Mermaid-Diagram:**

sequenceDiagram

autonumber

participant Agg as FL Aggregator

participant Client as FreshLens Client (Logic)

participant FL as FL Client Adapter

participant FT as Local Trainer

participant Reg as Model/Schema Registry

Agg-\>\>Client: RoundInfo (sampling, round_id)

Client-\>\>FL: join_round(round_id)

Client-\>\>FT: train_local(feedback_batch)

FT\--\>\>Client: local_model

Client-\>\>FL: calc_delta(local_model, base_model)

FL-\>\>Agg: send_update(delta, metrics) (TLS)

Agg-\>\>Agg: FedAvg(∑wᵢΔᵢ)/∑wᵢ

Agg-\>\>Reg: put(model_v{round+1}, metrics)

Client-\>\>Reg: get_latest()

Reg\--\>\>Client: model_v{round+1}

Client-\>\>FL: swap_model_atomically()

FL\--\>\>Client: ack

**Beschreibung:**

Client nimmt an einer FL-Runde teil, sendet Modell-Deltas an Aggregator, empfängt neues globales Modell.

**Ablauf:**

1.  **FL Aggregator**: Startet Runde → sendet RoundInfo an Clients (per Sampling).

2.  **Client (Logic Layer)**:

    - Prüft Opt-in/Netzverbindung

    - Lädt lokales Modell + Feedback-Daten

    - Führt kurzes lokales Training durch

3.  **Client (FL Service)**: Berechnet Deltas (Gewichte/Gradienten)

4.  **Client → Aggregator**: Sendet Deltas + Trainingsmetriken (TLS, JSON/Binär)

5.  **Aggregator**: Führt FedAvg Aggregation durch.

6.  **Aggregator** → **Registry**: Speichert neue Modellversion + globale Metriken.

7.  **Client** → **Registry** (oder Aggregator): Holt neues Modell, ersetzt lokal.

**Architektur-Besonderheiten:**

- Datenschutz: nur Deltas, keine Rohbilder.

- Fehlertolerant: Bei Verbindungsabbruch → lokales Modell bleibt aktiv.

- Runde ≤ 10 s im Hackathon-Setup (simulierte Clients).

## 8.4 Szenario 4 -- Offline-Nutzung mit späterer Synchronisation

**Mermaid-Diagram:**

sequenceDiagram

autonumber

actor User as Endnutzer:in

participant UI as UI Layer

participant Logic as Logic Layer

participant Infer as Inference (lokal)

participant FL as FL Client Adapter

participant Agg as FL Aggregator

User-\>\>UI: Foto aufnehmen/klassifizieren

UI-\>\>Logic: onPhoto(image)

Logic-\>\>Infer: predict(tensor)

Infer\--\>\>Logic: label, confidence

Logic\--\>\>UI: Ergebnis anzeigen (offline möglich)

par später: Netzwerk wird verfügbar

Logic-\>\>FL: ready_for_round()

FL-\>\>Agg: join_when_invited() (TLS)

Agg\--\>\>FL: RoundInfo

FL-\>\>Logic: trigger_local_train()

and

Logic-\>\>FL: send_update(delta, metrics)

FL-\>\>Agg: update() (TLS)

end

**Beschreibung:**

User klassifiziert Lebensmittel offline; sobald Netz zurück ist, werden Feedback-Daten im FL genutzt.

**Ablauf:**

1.  **User** macht Fotos → Klassifikation wie in Szenario 1.

2.  **Feedback** wird lokal gespeichert.

3.  **Netzwerk reconnect** erkannt → FL Controller triggert Teilnahme an nächster Aggregationsrunde.

4.  Ablauf wie Szenario 3 (Schritte 2--7).

**Architektur-Besonderheiten:**

- Erfüllt **Offline-First**.

- Geringe Netzlast, da nur Modell-Deltas gesendet werden.

## 8.5 Szenario 5 -- Fehlerfall: Ungültiges oder unbrauchbares Bild

**Mermaid-Diagram:**

sequenceDiagram

autonumber

actor User as Endnutzer:in

participant UI as UI Layer

participant Logic as Logic Layer

participant Pre as Preprocessing

participant Infer as Inference

User-\>\>UI: Bild hochladen (unscharf / kein Lebensmittel)

UI-\>\>Logic: onPhoto(image)

Logic-\>\>Pre: preprocess(image)

Pre\--\>\>Logic: tensor or error(no_food_detected)

alt Fehler im Preprocessing

Logic\--\>\>UI: Fehlermeldung \"Kein Lebensmittel erkennbar\"

else Pre ok, Fehler in Inferenz

Logic-\>\>Infer: predict(tensor)

Infer\--\>\>Logic: error(low_confidence/invalid_input)

Logic\--\>\>UI: Fehlermeldung + Hinweis erneut fotografieren

end

**Beschreibung:**

System erkennt, dass kein Lebensmittel erkennbar ist.

**Ablauf:**

1.  **User** lädt unscharfes/leeres Bild hoch.

2.  **Preprocessing** oder **Inference Service** wirft Fehlercode „no_food_detected".

3.  **Logic Layer** → **UI Layer**: Klare Fehlermeldung, Hinweis auf erneute Aufnahme.

4.  Keine Speicherung, kein FL-Trainingstrigger.

**Architektur-Besonderheiten:**

- Stabilität: Keine Abstürze bei fehlerhaften Eingaben.

- UX: Sofortige Rückmeldung, ohne Nutzer warten zu lassen.

## 8.6 Szenario 6 -- Demo-Modus für Hackathon

**Mermaid-Diagram:**

sequenceDiagram

autonumber

participant Demo as Demo Controller

participant C1 as Client #1

participant C2 as Client #2

participant Cn as Client #N

participant Agg as FL Aggregator

participant Reg as Model Registry

participant UI as Demo Dashboard

Demo-\>\>C1: start_sim()

Demo-\>\>C2: start_sim()

Demo-\>\>Cn: start_sim()

par parallele Runden

C1-\>\>Agg: send_update(delta1, metrics1) (TLS)

C2-\>\>Agg: send_update(delta2, metrics2) (TLS)

Cn-\>\>Agg: send_update(deltaN, metricsN) (TLS)

end

Agg-\>\>Agg: FedAvg + metrics_aggregate

Agg-\>\>Reg: put(model_v{r+1}, metrics_global)

UI-\>\>Reg: poll_metrics()

Reg\--\>\>UI: metrics_global, runden_id

UI-\>\>UI: Render: Accuracy-Chart, Rundenfortschritt, Beispiel-Heatmaps

**Beschreibung:**

Mehrere simulierte Clients nehmen an FL teil; UI zeigt Live-Metriken und Heatmaps.

**Ablauf:**

1.  **Demo Controller** startet N Client-Instanzen (lokal/Docker).

2.  Jede Instanz führt zufällig gewählte Klassifikationen + Feedback durch.

3.  FL-Runden wie Szenario 3, mit Aggregation im Sekundenbereich.

4.  UI (Demo Dashboard) zeigt: Accuracy Verlauf, Rundenanzahl, Beispiel-Heatmaps.

**Architektur-Besonderheiten:**

- Ermöglicht Storytelling für Jury: „Viele Nutzer trainieren gemeinsam -- ohne ihre Daten preiszugeben".

- Minimaler Netzwerk-Overhead, schnelle visuelle Effekte.

# Verteilungssicht

## 9.1 Ziel & Zweck

Die Verteilungssicht beschreibt, wie die Softwarebausteine von *FreshLens* auf die physische bzw. virtuelle Infrastruktur verteilt werden. Sie zeigt, welche **Knoten** (Geräte, Server, Container) existieren, welche **Bausteine** dort laufen, und über welche **Kanäle** sie kommunizieren.

Für den Hackathon ist eine **lokale Simulation** mit optionaler Cloud-Bereitstellung vorgesehen. Die Architektur ist so angelegt, dass sie später auf **tausende Clients** skalierbar ist.

## 9.2 Deployment-Übersicht

### 9.2.1 Hauptkomponenten & Knoten

  --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Knoten**                                      **Umgebung**                              **Enthaltene Bausteine**                                                                                              **Bemerkungen**
  ----------------------------------------------- ----------------------------------------- --------------------------------------------------------------------------------------------------------------------- ----------------------------------------------------------------------------------
  **Client-Gerät (Smartphone, Tablet oder PC)**   Lokale App (Browser oder native)          UI Layer, Logic Layer, Service Layer (ONNXRuntime, FL Client Adapter, Tips/CO₂ Adapter), Data Layer (lokaler Cache)   Offline-first; Inferenz & Heatmap lokal; Feedback-Speicher; FL-Deltas bei Opt-in

  **FL Aggregator**                               Server oder lokale VM/Container           Aggregator-Logik (FedAvg, Metriken, DP optional), Client Manager, Model-Publisher                                     Hackathon: lokal in Docker; später: skalierbar in Cloud (z. B. Kubernetes)

  **Model-/Schema-Registry**                      Dateisystem oder S3/MinIO Storage         Artefakt- und Metadatenverwaltung                                                                                     Hackathon: lokale Ordnerstruktur; später: Cloud-Storage mit Versionierung

  **Optionale Services**                          Optional lokal oder API-Endpunkt          Tips/Recipes Service, CO₂-Estimator                                                                                   Hackathon: lokale Tabellen oder Mock-API

  **Demo-Dashboard**                              Browser, Streamlit oder anderes UI-Tool   Metrik-Visualisierung, Heatmaps                                                                                       Hackathon: Teil des Client-UIs oder separater Container
  --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## 9.3 Verteilung im Hackathon (lokal)

**Textuelles Deploymentdiagramm (Mermaid):**

mermaid

KopierenBearbeiten

graph TD

subgraph Client-Gerät

UI\[UI Layer\] \--\> Logic\[Logic Layer\]

Logic \--\> Service\[Service Layer\]

Service \--\> Data\[Data Layer\]

end

subgraph Lokale Docker-Umgebung

Agg\[FL Aggregator\]

Reg\[Model/Schema Registry\]

Opt\[Optionale Services (Mock)\]

end

Client-Gerät \<\--\> Agg

Agg \<\--\> Reg

Client-Gerät \<\--\> Opt

**Beschreibung:**

- Mehrere simulierte Clients können auf **einem PC** laufen (Docker oder native Prozesse).

- Aggregator & Registry laufen ebenfalls lokal (Docker-Container).

- Optionale Services können als **lokale Python-Skripte** oder Tabellen in der App integriert werden.

- Kommunikation zwischen Client und Aggregator erfolgt über **localhost** (HTTPS oder HTTP für Demo).

## 9.4 Verteilung in einer skalierbaren Cloud-Variante

**Textuelles Deploymentdiagramm (Mermaid):**

mermaid

KopierenBearbeiten

graph TD

subgraph Edge-Clients

C1\[Client 1 - Mobile\]

C2\[Client 2 - Desktop\]

Cn\[Client n - IoT/Tablet\]

end

subgraph Cloud/Kubernetes

Agg\[FL Aggregator Deployment\]

Reg\[Model/Schema Registry - S3/MinIO\]

Tips\[Tips/Recipes Service\]

CO2\[CO₂ Estimator Service\]

end

C1 \<\--\> Agg

C2 \<\--\> Agg

Cn \<\--\> Agg

Agg \<\--\> Reg

C1 \<\--\> Tips

C1 \<\--\> CO2

**Beschreibung:**

- **Clients**: laufen auf Benutzergeräten (Mobile App, PWA, Desktop-App).

- **Aggregator**: als skalierbare Deployment-Instanz (Kubernetes, Autoscaling).

- **Registry**: S3/MinIO-Storage, ggf. CDN für schnellen Modell-Download.

- **Optionale Services**: können in eigenen Pods laufen oder als externe APIs angebunden werden.

- **Security**: Alle Verbindungen TLS-verschlüsselt, API-Gateway für zentrale Authentifizierung.

## 9.5 Kommunikationskanäle & Protokolle

  ---------------------------------------------------------------------------------------------------------------------
  **Von**         **Nach**             **Kanal/Protokoll**       **Zweck**
  --------------- -------------------- ------------------------- ------------------------------------------------------
  Client-App      FL Aggregator        HTTPS (REST/gRPC)         Übertragung von FL-Deltas & Empfang globaler Modelle

  FL Aggregator   Registry             HTTPS/S3 API              Speichern/Abrufen von Modellen & Metriken

  Client-App      Registry             HTTPS/S3 API              Abruf neuester Modellversion

  Client-App      Optionale Services   HTTPS REST (oder lokal)   Tipps/Rezepte, CO₂-Schätzung

  Client intern   Client intern        In-Process Calls          Preprocessing, Inferenz, Heatmap
  ---------------------------------------------------------------------------------------------------------------------

## 9.6 Deployment-Artefakte (MVP)

- **Docker-Compose Profile**:

  - client -- FreshLens-App mit UI/Logic/Service/Data.

  - aggregator -- FL Aggregator mit Flower.

  - registry -- MinIO oder lokales Filesystem.

  - mock-services -- Optional für Tipps/CO₂.

- **Build-Artefakte**:

  - freshlens_client:latest (Docker-Image oder Python-Package).

  - fl_aggregator:latest (Docker-Image mit Flower-Server).

  - model_registry (Ordner oder MinIO-Bucket).

## 9.7 Besondere Anforderungen an die Verteilung

- **Offline-First**: Client muss unabhängig vom Aggregator funktionieren.

- **Geringe Hardwareanforderungen**: Aggregator kann auf Raspberry Pi oder schwachem VM-Host laufen (Hackathon-Demo).

- **Sichere Aggregation**: Optional Secure Aggregation auf Aggregator-Knoten.

- **Einfache Migration**: Lokale Docker-Umgebung → Cloud-Kubernetes ohne Codeänderung.

# Technische Sicht

## 10.1 Ziel & Scope

Die technische Sicht beschreibt die **konkreten Technologien, Protokolle, Bibliotheken und Artefakte**, mit denen die in der Baustein‑ und Laufzeitsicht definierten Funktionen umgesetzt werden. Sie dient als **Arbeitsgrundlage für Implementierung, Test und Betrieb** (Hackathon‑Demo lokal, später Cloud).

## 10.2 Technologie‑Stack (MVP, mit Minimalversionen)

  ---------------------------------------------------------------------------------------------------------------
  **Bereich**          **Auswahl**                                **Begründung**
  -------------------- ------------------------------------------ -----------------------------------------------
  Programmiersprache   Python ≥ 3.10                              Schnelle Entwicklung, breites CV/FL‑Ökosystem

  UI                   Streamlit ≥ 1.33                           „One‑Click"-UX, schneller Prototyp

  CV/ML Training       PyTorch ≥ 2.2, TorchVision                 Transfer Learning, guter ONNX‑Export

  Edge‑Inferenz        ONNX Runtime ≥ 1.17                        Portabel, schnell auf CPU, Quantisierung

  Federated Learning   Flower (flwr) ≥ 1.8                        Einfache Clients/Server, Simulation möglich

  Explainability       torch‑grad‑cam o. ä.                       Grad‑CAM/Grad‑CAM++

  Artefaktablage       Dateisystem (lokal) / MinIO (S3)           Einfache Registry & Versionierung

  Container            Docker / Docker Compose                    Reproduzierbares Demo‑Setup, Cloud‑Pfad

  Tests/CI             pytest, ruff/black, mypy, GitHub Actions   Qualitätssicherung, schnelle Checks
  ---------------------------------------------------------------------------------------------------------------

## 10.3 Schichten & interne APIs (technische Abbildung)

- **UI‑Layer (Streamlit)** ruft **Logic‑Layer** über interne Python‑Funktionen/Controller auf.

- **Logic‑Layer** konsumiert **Service‑Layer‑Adapter** (ONNX‑Runtime, FL‑Client, Model‑IO, Explainability, optionale Provider).

- **Data‑Layer**: lokaler Cache (Modelle, Settings, temporäre Artefakte), keine PII.

### Kern‑Interfaces (Python, sinngemäß)

python

KopierenBearbeiten

class IInferService:

def predict(self, image_np: \"HWC uint8\") -\> dict: \# {label, confidence, heatmap?}

\...

class IExplainabilityService:

def heatmap(self, image_np, target_label: str) -\> \"HWC float32\":

\...

class IFLClient:

def train_local(self, feedback_batch) -\> \"LocalModel\":

\...

def compute_delta(self, base_model, local_model) -\> bytes: \# binär (weights/lora)

\...

def send_update(self, round_id: int, delta: bytes, metrics: dict) -\> None:

\...

def pull_global(self) -\> \"ModelRef\":

\...

class IModelRegistry:

def get_latest(self) -\> tuple\[str, dict\]: \# (artifact_uri, meta)

def put(self, version: str, artifact_path: str, metrics: dict) -\> None:

\...

## 10.4 Externe Schnittstellen

### 10.4.1 Client ↔ FL‑Aggregator (REST/gRPC)

**Transport:** HTTPS, optional gRPC\
**Auth:** statischer Token im MVP (Header: Authorization: Bearer \<token\>)

**REST‑Endpoints (OpenAPI‑Skizze):**

yaml

KopierenBearbeiten

openapi: 3.0.3

info: {title: FreshLens FL Aggregator API, version: 0.1}

paths:

/fl/round:

get:

summary: Round info & sampling

responses:

\'200\': {description: ok}

/fl/update:

post:

summary: Client sends delta + metrics (TLS)

requestBody:

content:

multipart/form-data:

schema:

type: object

properties:

round_id: {type: integer}

client_id: {type: string}

delta: {type: string, format: binary}

metrics: {type: string, description: \"JSON\"}

responses:

\'204\': {description: accepted}

/fl/model/latest:

get:

summary: Download latest global model

responses:

\'200\':

content:

application/octet-stream: {}

/fl/metrics:

get:

summary: Global metrics for dashboard

responses:

\'200\': {description: ok}

*(Optional gRPC -- Proto‑Skizze)*

proto

KopierenBearbeiten

service Federated {

rpc GetRoundInfo (RoundRequest) returns (RoundInfo);

rpc SendUpdate (UpdateRequest) returns (Ack);

rpc GetLatestModel (ModelRequest) returns (ModelBlob);

rpc GetMetrics (Empty) returns (Metrics);

}

### 10.4.2 Aggregator ↔ Model/Schema‑Registry

- **S3/MinIO API** oder Filesystem‑Writes.

- Artefakte: model_v{round}.onnx, metrics_v{round}.json, version.json

### 10.4.3 Optionale Provider (REST, lokal ersetzbar)

- **Tips/Recipes**: GET /tips?class=tomato&state=borderline → JSON‑Liste

- **CO₂‑Estimator**: GET /co2?class=banana&qty=1 → {co2_kg: 0.3}\
  *(MVP: Tabellen im Code statt externer Dienste)*

## 10.5 Datenformate & Schemata

### 10.5.1 Bild‑I/O

- **Input**: JPEG/PNG 8‑bit, RGB; Preprocessing: Resize(256) → CenterCrop(224), Normalisierung (Mean/Std).

- **Heatmap**: HWC float32 \[0..1\], UI‑Overlay in PNG/Canvas.

### 10.5.2 Modell

- **Edge**: ONNX (Opset 17+), INT8 quantisiert, Zielgröße ≤ 100 MB.

- **Training/Server**: PyTorch (.pt) oder ONNX; Export/Import konsistent.

### 10.5.3 FL‑Delta & Metriken

- **Delta (binär)**: vollständige Gewichte *oder* Adapter (LoRA) als gepacktes Archiv (.npz/FlatBuffers).

- **Metrics (JSON)** -- Beispiel:

json

KopierenBearbeiten

{

\"round\": 12,

\"client_id\": \"abc123\",

\"num_samples\": 64,

\"train_loss\": 0.42,

\"val_acc\": 0.81,

\"latency_ms\": 750

}

### 10.5.4 Registry‑Metadaten

json

KopierenBearbeiten

{

\"version\": \"v12\",

\"artifact\": \"s3://freshlens/models/model_v12.onnx\",

\"created_at\": \"2025-08-10T10:30:00Z\",

\"metrics\": { \"val_acc\": 0.83, \"val_loss\": 0.37 },

\"compat\": { \"onnx_opset\": 17, \"input_size\": \[224, 224, 3\] }

}

## 10.6 Konfiguration, Secrets & Profile

**Konfigurationsquellen:** .env, Environment Variablen, config.py\
**Profile:** dev (lokal), demo (Hackathon), cloud (Kubernetes)

  -----------------------------------------------------------------------------------
  **Schlüssel**     **Beispiel**                           **Zweck**
  ----------------- -------------------------------------- --------------------------
  FL_ENDPOINT       https://localhost:8443                 Aggregator‑URL

  FL_TOKEN          secret-token                           Client‑Auth

  REGISTRY_URI      file:///models/ bzw. s3://freshlens/   Artefaktablage

  MODEL_PATH        \~/.freshlens/models/model.onnx        Edge‑Modellpfad

  HEATMAP_ENABLED   true                                   Explainability Toggle

  QUANTIZE_INT8     true                                   Modellkompression

  BATCH_SIZE        8                                      Lokales Fine‑Tuning

  MAX_INFER_MS      3000                                   UX‑Budget

  TLS_CERT_PATH     /etc/certs/fullchain.pem               HTTPS Zertifikat (cloud)
  -----------------------------------------------------------------------------------

**Secrets‑Hygiene:**

- Keine Secrets im Repo; .env.example bereitstellen; lokale .env git‑ignored.

## 10.7 Sicherheit (Security) & Datenschutz

- **Transportverschlüsselung**: TLS für Client↔Aggregator & Aggregator↔Registry.

- **Auth**: Bearer‑Tokens im MVP; später mTLS/OIDC möglich.

- **Datensparsamkeit**: **keine** Rohbilder, **keine** PII; nur Deltas/Metriken.

- **Optionale DP/Clipping**: Gradient Clipping + DP‑Rauschen σ am Aggregator.

- **Consent/Opt‑in/out**: UI‑gesteuert; Widerruf stoppt Updates sofort.

- **Logs**: ohne PII; Edge‑Logs lokal, Server‑Logs rotation.

## 10.8 Build, Packaging & Deployment

### 10.8.1 Python Packaging

- Struktur: freshlens/ (client), fl_aggregator/ (server), registry/

- pyproject.toml mit Abhängigkeiten; Repro‑Build via uv oder pip-tools.

### 10.8.2 Docker‑Images (Beispiele)

- freshlens_client:latest -- UI + Logic + Services + ONNXRuntime

- fl_aggregator:latest -- Flower‑Server + TLS + Registry‑Client

- minio:latest (optional) -- Artefaktablage

### 10.8.3 Compose (MVP)

- Services: client\*n, aggregator, registry, mock-services

- Volumes: ./models:/models, \~/.freshlens:/cache

### 10.8.4 Kubernetes (später)

- Deployments: aggregator (HPA), registry (S3/MinIO), api-gateway

- ConfigMaps/Secrets für Endpoints/TLS/Token

- Ingress (TLS), optional Istio/Linkerd

## 10.9 Observability (Logs, Metriken)

- **Client**: Latenz (Inferenz), Heatmap‑Dauer, Fehlerraten (no_food_detected), FPS der Kamera (optional).

- **Aggregator**: Round‑Duration, Participants, Global val_acc/val_loss, Update‑Throughput.

- **Export**: JSON‑Metriken für Dashboard (Streamlit‑Kacheln), optional Prometheus‑Endpoints in Cloud.

## 10.10 Performance‑Buds & Tuning

- **Edge‑Inferenz ≤ 3 s** (95. Perzentil) auf CPU:

  - ONNX Runtime, INT8‑Quantisierung, Resize(256)→224, Batch=1.

- **FL‑Runde ≤ 10 s** (Hackathon‑Simulation):

  - geringe Steps/Client, kleine Deltas (LoRA), Sampling 10--20 %.

- **Modellgröße ≤ 100 MB**:

  - Post‑Training‑Quantization, optional Pruning.

- **Heatmap on‑demand**: async, kein Blocker für Ergebnisanzeige.

## 10.11 Teststrategie

- **Unit‑Tests**: Pre/Postprocessing, Label‑Mapping, Registry‑I/O.

- **Infer‑Smoke‑Test**: ONNX‑Modell laden + Dummy‑Bild → plausibles Label.

- **FL‑Sim‑Test**: 3--5 Clients, 2--3 Runden, Aggregation konsistent, Version++

- **Perf‑Tests**: Latenz & Throughput (lokal), Modellgröße Check.

- **Security‑Checks**: TLS‑Pflicht, Ablehnung ohne Token, kein Bild‑Endpoint.

## 10.12 Kompatibilität & Portabilität

- **OS**: Linux/Mac/Win (Client als Python/Streamlit), Mobile via PWA (später nativ).

- **CPU‑Only** kompatibel; GPU beschleunigt Heatmap/Training, aber optional.

- **ONNX** für Edge‑Portabilität, Export aus PyTorch.

## 10.13 Migrations‑ & Update‑Strategie

- **Model‑Versioning**: semver/round‑basiert (v{round}); latest_version in Registry.

- **Atomarer Swap** auf Client: Download → Verify Hash → Replace → Rollback bei Fehler.

- **Schema‑Patches (optional)**: neue Felder rückwärtskompatibel, Clients übernehmen bei Neustart.

## 10.14 Beispiel‑Flows (technisch)

### 10.14.1 Edge‑Inferenz

UI → Logic.preprocess → ONNXRuntime.run → Logic.postprocess → UI.render

### 10.14.2 FL‑Update

LocalTrainer.train → FLClient.compute_delta → HTTPS POST /fl/update → FedAvg → Registry.put → Client.pull_global

## 10.15 Offene Punkte / Risiken (technisch)

- **Secure Aggregation** aktuell optional (Komplexität vs. Demo‑Nutzen).

- **Explainability‑Kosten** auf schwacher Hardware → daher Toggle & async.

- **Datensatzqualität** beeinflusst Genauigkeit; Hackathon‑Datensatz begrenzt.

- **Mobile Verpackung** (PWA/native) nach MVP einplanen.

# Querschnittliche Konzepte

## 11.1 Fachliches Modell (Domänenmodell, kompakt)

- **Kernobjekte:**

  - FoodItem (Bild, optional Kategorie‑Hinweis)

  - Prediction (label ∈ {frisch, grenzwertig, verdorben}, confidence ∈ \[0..1\], timestamp)

  - Feedback (ok:boolean, corrected_label? )

  - EdgeModel (version, hash, onnx_caps, quantization)

  - FLDelta (binär serialisierte Update‑Artefakte + Metriken)

  - GlobalModel (version, metrics, artifact_uri)

- **Invarianten:**

  - Rohbilder verlassen nie das Gerät.

  - Prediction ist nur für das **lokal** genutzte EdgeModel gültig.

  - Feedback wird **nur** lokal für Fine‑Tuning/FLDelta verwendet.

## 11.2 UX/Interaction (One‑Click, Barrierefreiheit, Erklärbarkeit)

- **One‑Click‑Flow:** Foto → Ergebnis in ≤ 3 s → optional Heatmap.

- **Darstellung:** Farbkodierung (grün/gelb/rot), Klartext, Confidence (z. B. „78 %").

- **Erklärbarkeit (optional):** Grad‑CAM‑Overlay („Diese Bereiche waren entscheidend.").

- **Barrierefreiheit:** ausreichende Kontraste, Tastatur‑Nutzung, Alt‑Texte für Heatmaps, skalierbare Schriftgrößen.

- **Fehlermeldungen:** kurze, konkrete Hinweise („Kein Lebensmittel erkennbar. Bitte erneut fotografieren.").

- **Datenschutzkommunikation (in‑App):** Kurztext + Opt‑in/out für FL, jederzeit widerrufbar.

## 11.3 Security & Privacy (Privacy‑by‑Design)

- **Datenminimierung:** kein Versand von Rohbildern/PII, nur Deltas/Metriken.

- **Transport:** TLS erzwungen (Client↔Aggregator, Aggregator↔Registry).

- **Authentisierung/Autorisierung:** MVP: Bearer‑Token; später mTLS/OIDC.

- **Federated Learning‑Härtung:** Gradient Clipping; optional Differential Privacy (σ, Clip‑Norm).

- **Logging:** ohne PII; Edge‑Logs lokal; Server‑Logs rotiert.

- **Berechtigungen:** Prinzip der geringsten Rechte (Aggregator ohne Zugriff auf Rohdaten; Registry ohne Client‑Schlüssel).

- **Wider­rufsrecht:** Opt‑out stoppt FL‑Updates sofort; lokales Modell bleibt funktional.

## 11.4 Datenlebenszyklus (Edge‑zentrisch)

  ------------------------------------------------------------------------------------------------------------
  **Phase**    **Ort**          **Inhalt**                        **Retention/Regeln**
  ------------ ---------------- --------------------------------- --------------------------------------------
  Aufnahme     Gerät            JPEG/PNG im RAM                   keine Server‑Persistenz

  Preprocess   Gerät            Tensoren                          flüchtig

  Inferenz     Gerät            Output‑Vektoren                   flüchtig

  Anzeige      Gerät            Label+Confidence (+Heatmap)       UI‑Cache optional

  Feedback     Gerät            Label/Korrektur                   lokal puffern

  FL‑Update    Gerät→Server     Delta + Metriken (keine Bilder)   Server speichert **nur** global aggregiert

  Registry     Server/Storage   GlobalModel + Metrics             versioniert; keine PII
  ------------------------------------------------------------------------------------------------------------

## 11.5 Fehlermanagement & Resilienz

- **Kategorien:** Benutzerfehler (schlechtes Bild), technische Fehler (Timeout, Netzwerk), Modellfehler (niedrige Confidence).

- **Strategie:**

  - Benutzerfehler → freundliche, konkrete Hilfen.

  - Netzwerkfehler → Offline‑Fallback; Retry‑Backoff für FL.

  - Modellfehler → „unsicher" anzeigen + Tipp, neues Foto zu machen; Heatmap deaktivieren wenn zu teuer.

- **Grenzwerte:** Max. Inferenzzeit (z. B. 3000 ms) → UI informiert, Ergebnis folgt ggf. „später", Heatmap asynchron.

## 11.6 Observability (Metriken, Tracing, Health)

- **Client‑Metriken:** Latenz Inferenz, Heatmap‑Zeit, Fehlerraten (no_food_detected), Modellversion.

- **Aggregator‑Metriken:** Runden‑Dauer, Anzahl Teilnehmer, globale Accuracy/Val‑Loss, Update‑Throughput.

- **Health‑Checks:** /healthz auf Aggregator (Ready/Liveness); Registry‑Reachability.

- **Dashboard (Demo):** Streamlit‑Kacheln für Accuracy‑Verlauf, Runden‑ID, Beispiel‑Heatmaps.

- **Datenschutz:** Metriken strikt ohne PII, nur aggregiert.

## 11.7 Internationalisierung & Lokalisierung

- **Text‑Kataloge:** UI‑Strings zentral; Sprachen: DE (Default), EN (für Devpost).

- **Formate:** Dezimalzeichen, Datums‑/Zeitformat lokalisiert.

- **Technik:** einfache Schlüssel‑basierte Lookup‑Funktion; keine Laufzeit‑Übersetzung externer Dienste.

## 11.8 Konfiguration & Feature‑Flags

- **Quellen:** .env + config.py + ENV‑Variablen.

- **Wichtige Flags:**

  - HEATMAP_ENABLED (true/false)

  - QUANTIZE_INT8 (true/false)

  - FL_ENABLED (true/false)

  - OFFLINE_ONLY (true/false)

  - MODEL_SOURCE (registry\|local)

- **Profiles:** dev, demo (Hackathon), cloud.

- **Sicherheits‑Konfig:** Zertifikate/Token nie ins Repo, \*.example bereitstellen.

## 11.9 Performance‑Konzept

- **Zielwerte:** Inferenz ≤ 3 s (95P), FL‑Runde ≤ 10 s (Demo), Modell ≤ 100 MB.

- **Maßnahmen:**

  - ONNX Runtime + INT8‑Quantisierung; 224px Input; Batch=1.

  - Heatmap asynchron/on‑demand.

  - FL mit kleinen lokalen Steps, LoRA/kompakte Deltas, Client‑Sampling.

- **Monitoring:** per‑Request Latenz, Perzentile, Warnschwellen in UI.

## 11.10 Caching & Versionierung

- **Client‑Cache:** Modell‑Artefakt + Hash, atomarer Swap; Rollback auf v-1.

- **Registry:** semver/round‑basiert (v{round}), latest_version als Zeiger.

- **HTTP‑Caching:** ETag/If‑None‑Match bei Modell‑Download (Cloud‑Variante).

## 11.11 Federated‑Learning‑Konzepte (Betriebsregeln)

- **Rundensteuerung:** Aggregator startet Runden, sampled Clients (z. B. 10--20 %).

- **Update‑Typen:** volle Gewichte *oder* Adapter (LoRA); Binärformat definiert.

- **Sicherheit:** TLS Pflicht; optional Secure Aggregation (Summe ohne Einzeleinblick).

- **Qualität:** Aggregator validiert global gegen Referenz‑Split; veröffentlicht Metriken.

- **Fairness:** einfache Gewichtung nach Samples; perspektivisch Robust‑Aggregation (Trimmed‑Mean/Krum) möglich.

## 11.12 Explainability (XAI) -- Leitlinien

- **Methode:** Grad‑CAM/Grad‑CAM++ für Klassifikationslayer.

- **Nutzung:** nur auf Nutzerwunsch oder bei „grenzwertig" automatisch.

- **Darstellung:** halbtransparente Heatmap; Legende („wärmer = relevanter").

- **Performance:** GPU nutzt, sonst CPU; kein Blocker für Ergebnisanzeige.

- **Grenzen (Hinweis):** „Erklärung ist heuristisch, nicht beweisend."

## 11.13 Zugriffsschicht & Adapter (Austauschbarkeit)

- **Service‑Adapter:** IInferService, IExplainabilityService, IFLClient, IModelRegistry.

- **Ziel:** Austausch von ONNXRuntime/TFLite, Flower/TFF, MinIO/FS ohne UI/Logic‑Änderung.

- **Version‑Kompatibilität:** Adapter prüfen Modell‑Metadaten (opset, input‑shape).

## 11.14 API‑Versionierung & Kompatibilität

- **Aggregator‑API:** /v1/\* Endpunkte; breaking changes → /v2/\*.

- **Rückwärtskompatible Felder:** neue optionale JSON‑Keys tolerieren; strikte Schema‑Validierung serverseitig.

## 11.15 Test‑ und Qualitätssicherung (cross‑cutting)

- **Kontrakt‑Tests:** Client↔Aggregator (Delta‑Upload, Modell‑Fetch).

- **Smoke‑Tests:** ONNX‑Laden + Dummy‑Inference.

- **XAI‑Tests:** Heatmap‑Konsistenz (Formate, Overlays).

- **FL‑Sim‑Tests:** mehrere Clients, 2--3 Runden, deterministische Aggregation.

- **Security‑Tests:** TLS erzwungen, 401/403 ohne Token, keine Upload‑Rohbilder.

- **Leistungstests:** Latenz‑Budget, Modellgröße, Round‑Duration.

- **CI‑Checks:** Lint/Type/Unit, Container‑Build, Artefakt‑Hash‑Verify.

## 11.16 Accessibility (A11y) -- Minimal‑Standard

- **Kontraste & Farben:** WCAG AA; Rot/Grün zusätzlich mit Symbol/Text.

- **Tastaturbedienung:** alle Aktionen erreichbar; Fokus‑Ringe sichtbar.

- **Screenreader:** ARIA‑Labels für Ergebnis/Confidence/Heatmap.

- **Animationen:** reduzierbar (Motion‑Sickness vermeiden).

## 11.17 Compliance & Ethik

- **DSGVO‑Konformität:** Opt‑in/out; Datensparsamkeit; transparente Hinweise.

- **Bias‑Risiko:** Trainingsdaten dokumentieren; Fehlklassifikationen sichtbar machen; Feedback erleichtern.

- **Rechtliche Hinweise:** „Kein medizinischer/chemischer Test; nur visuelle Einschätzung."

## 11.18 DevEx & Betriebsregeln

- **Repo‑Struktur:** freshlens_client/, fl_aggregator/, registry/, docs/.

- **ADR‑Ordner:** wichtige Architekturentscheidungen knapp dokumentieren.

- **Runbooks:** Start/Stop, Zertifikatswechsel, Modell‑Rollback.

- **Release‑Prozess:** Tagging pro Demo‑Stand (Devpost), Release‑Notes, Artefakt‑Hashes.

## 11.19 Fehlerbudget & SLO‑Skizzen (für später)

- **SLO Client:** 95 % Inferenz ≤ 3 s; Fehlerquote (no_food_detected) ≤ 5 % je Datensatzqualität.

- **SLO Aggregator:** 99 % erfolgreiche Rundenstarts; Round‑Duration ≤ 10 s (Demo).

- **Fehlerbudget:** dokumentiert, um Prioritäten (Features vs. Stabilität) zu steuern.

# Architekturentscheidungen

  ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **ID**   **Entscheidung**                                                          **Alternativen**                             **Begründung**                                                                                                           **Status**   **Datum**
  -------- ------------------------------------------------------------------------- -------------------------------------------- ------------------------------------------------------------------------------------------------------------------------ ------------ ------------
  AD-01    **Programmiersprache: Python ≥ 3.10**                                     Java, JavaScript/Node.js                     Python bietet breite CV/ML-Bibliotheken, schnelles Prototyping, direkte Integration von PyTorch, Flower, ONNX Runtime.   Festgelegt   2025-08-10

  AD-02    **ML-Framework: PyTorch für Training + ONNX Runtime für Inferenz**        TensorFlow + TFLite, OpenVINO                PyTorch bietet flexible Entwicklung, ONNX ermöglicht portables, schnelles Edge-Deployment.                               Festgelegt   2025-08-10

  AD-03    **Federated Learning-Framework: Flower**                                  TensorFlow Federated, PySyft                 Flower ist leichtgewichtig, Python-basiert, unterstützt Simulation und reales FL, geringe Einstiegshürde.                Festgelegt   2025-08-10

  AD-04    **Architekturmuster: Schichtenarchitektur (UI, Logic, Service, Data)**    Monolithische Struktur, Clean Architecture   Ermöglicht klare Trennung, schnelle Anpassung, Austauschbarkeit einzelner Services (z. B. FL-Adapter).                   Festgelegt   2025-08-10

  AD-05    **Privacy-by-Design: Rohbilder verlassen nie das Endgerät**               Zentrale Bildverarbeitung                    Maximale DSGVO-Konformität, erhöht Vertrauen, erleichtert internationale Skalierung.                                     Festgelegt   2025-08-10

  AD-06    **Erklärbarkeit (Grad-CAM optional)**                                     Keine XAI, LIME, SHAP                        Grad-CAM ist für CNNs leicht zu implementieren, visuell verständlich, geringe Integrationstiefe.                         Festgelegt   2025-08-10

  AD-07    **Quantisierung: INT8 für Edge-Modelle**                                  FP16, FP32                                   INT8 reduziert Modellgröße und Latenz, erhält für den Use Case ausreichende Genauigkeit.                                 Festgelegt   2025-08-10

  AD-08    **Offline-First: Lokale Inferenz immer möglich**                          Cloud-only Prediction                        Unabhängigkeit von Netzwerk, bessere UX, für Nachhaltigkeitsargument wichtig.                                            Festgelegt   2025-08-10

  AD-09    **Deployment Hackathon: Docker-Compose**                                  Manuelles Starten, Kubernetes                Reproduzierbare Demo-Umgebung, einfache Simulation mehrerer Clients.                                                     Festgelegt   2025-08-10

  AD-10    **Deployment später: Cloud-native (Kubernetes)**                          Bare-metal, Serverless                       Skalierbarkeit für tausende Clients, Flexibilität für Updates.                                                           Geplant      2025-08-10

  AD-11    **Modell-Registry: MinIO/S3 API**                                         Git LFS, Artefakte im Code                   Saubere Versionierung, schnelles Verteilen, kompatibel mit Cloud-CDN.                                                    Festgelegt   2025-08-10

  AD-12    **Kommunikation Client↔Aggregator: HTTPS REST (MVP)**                     gRPC-only                                    REST ist im Hackathon einfacher zu debuggen, gRPC später für Effizienz möglich.                                          Festgelegt   2025-08-10

  AD-13    **Sicherheitsmodell MVP: Bearer Token**                                   mTLS, OAuth2/OIDC                            Für Hackathon ausreichend, später erweiterbar auf mTLS/OIDC.                                                             Festgelegt   2025-08-10

  AD-14    **FL-Deltas: komplette Gewichte oder LoRA-Adapter**                       Nur komplette Gewichte                       LoRA-Adapter reduzieren Netzlast, beschleunigen Runden, flexibel umschaltbar.                                            Festgelegt   2025-08-10

  AD-15    **Explainability-Auslösung: On-demand / bei „grenzwertig"**               Immer anzeigen                               Spart Rechenzeit, Heatmap nur wenn relevant.                                                                             Festgelegt   2025-08-10

  AD-16    **UI-Technologie: Streamlit**                                             React/Next.js, Qt                            Ermöglicht sehr schnellen Prototyp mit minimalem Frontend-Aufwand.                                                       Festgelegt   2025-08-10

  AD-17    **Lizenz: Open Source (MIT oder Apache 2.0)**                             Proprietär                                   Fördert Nachnutzung, erleichtert Community-Beiträge, kompatibel mit Hackathon-Vorgaben.                                  Geplant      2025-08-10

  AD-18    **Mobile-Variante: PWA (später)**                                         Native Apps                                  PWA reduziert Plattformaufwand, schnelle Verfügbarkeit, offlinefähig.                                                    Geplant      2025-08-10

  AD-19    **Demo-Dashboard: Streamlit**                                             Grafana, custom Webapp                       Integration in bestehendes UI, keine separate Hosting-Logik nötig.                                                       Festgelegt   2025-08-10

  AD-20    **Performance-Ziele: Inferenz ≤ 3 s, Modell ≤ 100 MB, FL-Runde ≤ 10 s**   Keine festen Budgets                         Garantiert Jury- und UX-Anforderungen, messbar für Devpost-Impact.                                                       Festgelegt   2025-08-10
  ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Qualitätsanforderungen

## 11.1 Vollständige Liste (operationalisiert)

Hinweis: Prioritäten gemäß 🟢 hoch / 🟡 mittel / 🟠 niedrig.\
Jede Anforderung hat eine klare Akzeptanzbasis (messbar/prüfbar).

  -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **ID**   **Kategorie**          **Anforderung (kurz)**                **Beschreibung & Begründung**                                           **Akzeptanzkriterium / Messgröße**                                               **Prio**
  -------- ---------------------- ------------------------------------- ----------------------------------------------------------------------- -------------------------------------------------------------------------------- ----------
  QF-01    Funktionale Eignung    Klassifikation 3 Klassen              Lebensmittel als **frisch / grenzwertig / verdorben** klassifizieren.   API liefert label ∈ {fresh,borderline,spoiled} + confidence ∈ \[0,1\].           🟢

  QF-02    Funktionale Eignung    Explainability optional               Heatmap (Grad‑CAM) auf Wunsch anzeigen.                                 Heatmap generierbar für letzte Inferenz; UI‑Toggle vorhanden.                    🟠

  QS-01    Sicherheit/Privacy     **Kein Rohbild verlässt das Gerät**   Privacy‑by‑Design, FL nur mit Deltas.                                   In System‑/Netzwerk‑Audit: kein Endpoint für Bild‑Upload; nur Deltas/Metriken.   🟢

  QS-02    Sicherheit/Transport   TLS‑geschützte FL‑Kommunikation       Client↔Aggregator immer TLS.                                            Handshake erzwungen; Verbindungsversuch ohne TLS schlägt fehl.                   🟢

  QS-03    Recht/Compliance       DSGVO‑Konformität & Opt‑in/out        Einwilligung für FL; jederzeit widerrufbar.                             UI‑Dialog vorhanden; Widerruf stoppt Updates sofort (Log‑Nachweis).              🟢

  QU-01    Usability              **One‑Click UX**                      Foto → Ergebnis ohne Formulare.                                         ≤ 1 Interaktion bis Ergebnis; keine Pflichtfelder.                               🟢

  QU-02    Usability              Ergebnis‑Feedback                     „Stimmt / stimmt nicht" & Korrektur möglich.                            UI‑Controls vorhanden; Ereignisse werden lokal verarbeitet.                      🟢

  QE-01    Performance            **Inference ≤ 3 s**                   Lokal, 95‑Perzentil, CPU‑fähig.                                         Messung über 100 Bilder: p95 ≤ 3000 ms.                                          🟢

  QE-02    Performance            FL‑Runde ≤ 10 s (Demo)                Simulierte Clients im Hackathon.                                        Runde (Start→Publikation) ≤ 10 s bei N≈5--10.                                    🟢

  QE-03    Ressourcen             Modell ≤ 100 MB                       Für Download/Mobile.                                                    Artefaktgröße (ONNX) ≤ 100 MB (quantisiert).                                     🟢

  QA-01    Genauigkeit            **Top‑1 Accuracy ≥ 80 %**             Hackathon‑Datensatz.                                                    Validierung: Accuracy ≥ 0,80.                                                    🟢

  QA-02    Genauigkeit            Kontinuierliche Verbesserung          FL‑Runden erhöhen/halten Accuracy.                                      Nach ≥3 Runden: ΔAccuracy ≥ 0 (nicht schlechter).                                🟡

  QR-01    Zuverlässigkeit        Offline‑First                         Inferenz ohne Internet funktionsfähig.                                  Netz getrennt → Klassifikation weiterhin möglich.                                🟢

  QR-02    Robustheit             Fehlerhafte Bilder                    Keine Abstürze; klare Fehlermeldung.                                    „no_food_detected"/„low_confidence" → UI‑Hinweis.                                🟡

  QM-01    Änderbarkeit           Austauschbare Modelle                 Modellwechsel ohne UI‑Änderung.                                         Adapter‑Interface; Smoke‑Test lädt neues Modell erfolgreich.                     🟡

  QM-02    Änderbarkeit           FL‑Framework austauschbar             Flower ↔ TFF via Adapter.                                               Integrationstest mit TFF‑Stub möglich.                                           🟡

  QSc-01   Skalierbarkeit         Trennung Aggregator/Registry/UI       Cloud‑Deployment möglich.                                               Compose‑Profile; K8s‑Manifeste optional.                                         🟡

  QP-01    Portabilität           CPU‑Only lauffähig                    Keine GPU‑Pflicht.                                                      CI‑Job „CPU smoke infer" grün.                                                   🟢

  QI-01    Interoperabilität      S3/MinIO‑kompatible Registry          Artefakte & Metadaten verwalten.                                        GET latest/PUT version funktionieren gegen MinIO.                                🟡

  QX-01    Erklärbarkeit          Confidence/Heatmap                    Vertrauen erhöhen.                                                      UI zeigt Confidence; Heatmap optional.                                           🟠

  QN-01    Nachhaltigkeit         CO₂‑Hinweis (optional)                Motivation/Impact.                                                      UI‑Kachel optional; lokale Heuristik zulässig.                                   🟠

  QO-01    Observability          Demo‑Metriken sichtbar                Runden/Accuracy/Latenz.                                                 Live‑Kacheln im Demo‑Dashboard.                                                  🟡

  QT-01    Testbarkeit            Infer‑Smoke, FL‑Sim, Perf             Verlässliche MVP‑Qualität.                                              CI: 3 Stufen grün (unit/infer/perf).                                             🟡
  -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## 11.2 Qualitätsbaum (Übersicht)

Qualität (FreshLens)

├─ Funktionale Eignung

│ ├─ Klassifikation (QF-01)

│ └─ Explainability optional (QF-02)

├─ Sicherheit & Datenschutz

│ ├─ Kein Rohbild-Transfer (QS-01)

│ ├─ TLS überall (QS-02)

│ └─ DSGVO/Opt-in/out (QS-03)

├─ Benutzbarkeit

│ ├─ One-Click UX (QU-01)

│ └─ Feedback/Korrektur (QU-02)

├─ Performance & Ressourcen

│ ├─ Inferenz ≤ 3 s p95 (QE-01)

│ ├─ FL-Runde ≤ 10 s (QE-02)

│ └─ Modell ≤ 100 MB (QE-03)

├─ Genauigkeit

│ ├─ Accuracy ≥ 80 % (QA-01)

│ └─ FL-Verbesserung (QA-02)

├─ Zuverlässigkeit & Robustheit

│ ├─ Offline-First (QR-01)

│ └─ Fehlerhandling (QR-02)

├─ Änderbarkeit & Erweiterbarkeit

│ ├─ Modell-/Runtime-Adapter (QM-01)

│ └─ FL-Framework-Adapter (QM-02)

├─ Skalierbarkeit & Portabilität

│ ├─ Getrennte Deployments (QSc-01)

│ └─ CPU-Only lauffähig (QP-01)

├─ Interoperabilität

│ └─ S3/MinIO Registry (QI-01)

├─ Erklärbarkeit

│ └─ Confidence/Heatmaps (QX-01)

├─ Nachhaltigkeit (produktbezogen)

│ └─ CO₂-Hinweis (QN-01)

└─ Observability & Testbarkeit

├─ Demo-Metriken (QO-01)

└─ CI-Tests (QT-01)

## 11.3 Qualitätsszenarien (Nutzungs‑ & Änderungsszenarien)

Format: **\[ID\] Titel -- Kontext/Stimulus → Systemreaktion (mit Messgröße)**

### 11.3.1 Nutzungs­szenarien (Laufzeit)

1.  **US-01 Inferenz Standardfall**\
    *Kontext:* Smartphone mit durchschnittlicher CPU, stabile Lichtverhältnisse.\
    *Stimulus:* Nutzer:in nimmt Foto auf.\
    *Reaktion:* Lokale Inferenz liefert Label + Confidence.\
    *Messung:* **p95 ≤ 3 s** (QE‑01), korrekter Rückgabewert (QF‑01).

2.  **US-02 Offline‑First**\
    *Kontext:* Kein Internet.\
    *Stimulus:* Nutzer:in nimmt Foto auf.\
    *Reaktion:* Klassifikation funktioniert; kein Netzwerkzugriff.\
    *Messung:* Inferenz erfolgreich, keine Netzfehler (QR‑01).

3.  **US-03 Explainability on Demand**\
    *Kontext:* Ergebnis liegt vor; Heatmap‑Toggle aktiviert.\
    *Stimulus:* Nutzer:in klickt „Erklären".\
    *Reaktion:* Grad‑CAM Overlay erscheint asynchron.\
    *Messung:* Heatmap gerendert; Inferenz‑Latenz bleibt unverändert (QF‑02, QX‑01).

4.  **US-04 Fehlerhaftes Bild**\
    *Kontext:* Unscharfes Bild, kein Lebensmittel erkennbar.\
    *Stimulus:* Upload.\
    *Reaktion:* Klare Fehlermeldung, kein Absturz.\
    *Messung:* UI‑Hinweis „kein Lebensmittel erkennbar", Error‑Rate dokumentiert (QR‑02).

5.  **US-05 Feedback & Korrektur**\
    *Kontext:* Ergebnis ist falsch.\
    *Stimulus:* „Stimmt nicht" + korrektes Label.\
    *Reaktion:* Lokale Pufferung, optional Mini‑Feintuning.\
    *Messung:* Ereignis geloggt; lokales Fine‑Tuning ausführbar ≤ 2 s Setup (QU‑02).

6.  **US-06 Federated Round Online**\
    *Kontext:* Opt‑in aktiv, Netz vorhanden.\
    *Stimulus:* Aggregator startet Runde.\
    *Reaktion:* Client trainiert kurz, sendet Delta, erhält neues Modell.\
    *Messung:* Runde **≤ 10 s** bei N≈5--10, TLS erzwungen (QE‑02, QS‑02).

7.  **US-07 Privacy Enforcement**\
    *Kontext:* Normale Nutzung.\
    *Stimulus:* Klassifikation/FL‑Teilnahme.\
    *Reaktion:* **Kein** Rohbild‑Traffic, nur Deltas/Metriken.\
    *Messung:* Netzwerktrace ohne Bild‑Payload (QS‑01).

8.  **US-08 Genauigkeitsziel Demo**\
    *Kontext:* Hackathon‑Val‑Set.\
    *Stimulus:* Batch‑Inference.\
    *Reaktion:* Accuracy report.\
    *Messung:* **Top‑1 ≥ 80 %** (QA‑01).

9.  **US-09 Modell‑Download & Swap**\
    *Kontext:* Neue Version in Registry.\
    *Stimulus:* Client prüft „latest".\
    *Reaktion:* Download, Hash‑Verify, atomarer Swap.\
    *Messung:* Erfolgsquote ≥ 99 %, Rollback bei Fehler (QP‑01, QSc‑01).

10. **US-10 Demo‑Metriken live**\
    *Kontext:* Hackathon‑Demo.\
    *Stimulus:* Mehrere Runden.\
    *Reaktion:* Dashboard zeigt Accuracy, Rundenzeit, Teilnehmer.\
    *Messung:* Kacheln aktualisieren ≤ 2 s nach Rundenende (QO‑01).

### 11.3.2 Änderungs­szenarien (Evolvierbarkeit)

11. **CS-01 Modellwechsel**\
    *Stimulus:* Neues ONNX‑Modell.\
    *Änderung:* Artefakt austauschen.\
    *Erwartung:* Kein UI‑Code‑Change, Smoke‑Test grün.\
    *Messung:* Austausch ≤ 1 h Aufwand, Tests bestehen (QM‑01).

12. **CS-02 FL‑Framework‑Tausch**\
    *Stimulus:* Wechsel Flower → TFF.\
    *Änderung:* Adapter‑Implementierung.\
    *Erwartung:* Client/Server laufen weiter.\
    *Messung:* Integrations‑Demo ≤ 2 PT, vorhandene Tests grün (QM‑02).

13. **CS-03 Klassen‑Erweiterung**\
    *Stimulus:* Neue Lebensmittelkategorie.\
    *Änderung:* Label‑Liste + Training aktualisieren.\
    *Erwartung:* UI unverändert; nur Config/Model.\
    *Messung:* Neue Klasse erscheint; Regressionstests grün (QM‑01).

14. **CS-04 Performance‑Tuning**\
    *Stimulus:* p95 \> 3 s auf schwacher CPU.\
    *Änderung:* stärkere Quantisierung/Pruning.\
    *Erwartung:* Latenz sinkt, Accuracy bleibt ≥ 80 %.\
    *Messung:* p95 ≤ 3 s, Accuracy ≥ Ziel (QE‑01, QA‑01).

15. **CS-05 Secure Aggregation aktivieren**\
    *Stimulus:* Höhere Privacy‑Anforderung.\
    *Änderung:* Secure‑Agg in Aggregator.\
    *Erwartung:* Rundenzeit steigt nur moderat.\
    *Messung:* ΔRundenzeit ≤ +30 %, Funktionalität unverändert (QS‑01/02).

16. **CS-06 Cloud‑Umzug**\
    *Stimulus:* Skalierung → Kubernetes.\
    *Änderung:* Manifeste, Ingress/TLS, S3‑Backend.\
    *Erwartung:* Funktion identisch; Latenz stabil.\
    *Messung:* Smoke‑Tests grün; Round‑Time ±10 % (QSc‑01).

17. **CS-07 UI‑Framework‑Tausch**\
    *Stimulus:* Wechsel Streamlit → Web‑App.\
    *Änderung:* UI neu, Logic/Services bleiben.\
    *Erwartung:* Schnitterhaltung der internen Interfaces.\
    *Messung:* API‑Verträge unverändert; E2E‑Tests grün (QU‑01, QM‑01).

18. **CS-08 Logging/Observability ausbauen**\
    *Stimulus:* Bedarf an tieferen Metriken.\
    *Änderung:* Prometheus‑Exporter/Tracing.\
    *Erwartung:* Keine PII; geringe Overhead‑Kosten.\
    *Messung:* CPU‑Overhead \< 5 %, PII‑Scan ok (QO‑01, QS‑03).

## 11.4 Verifikation & Nachweisführung

- **Tests & Messungen:**

  - Inferenz‑Latenztest (p95), Accuracy‑Evaluation (Hackathon‑Val‑Set), Round‑Timer.

  - Netzwerktraces (kein Bild‑Payload).

  - TLS‑Erzwingungstest (Handshake required).

  - Smoke‑Tests für Modell‑Swap & Registry.

- **Artefakte:**

  - metrics_v{round}.json, perf_report.md, privacy_audit.md.

- **Abnahme im Hackathon:**

  - Live‑Demo (US‑01/02/06/10), Report (QA‑01/QE‑01/QE‑02/QS‑01/02), Code‑CI grün.

# Risiken und technische Schulden

## 12.1 Methodik & Legende

- **Wahrscheinlichkeit (P):** niedrig / mittel / hoch

- **Schaden (S):** niedrig / mittel / hoch

- **Risikostufe (R):** Heuristik aus P×S → *niedrig / mittel / hoch / kritisch*

- **Status:** offen / reduziert / akzeptiert / geschlossen

- **Zeithorizont:** **H** Hackathon‑kritisch (jetzt), **K** Kurzfristig (≤ 4 Wochen), **M** Mittelfristig (≤ 3 Monate)

  -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **ID**   **Titel**                                    **Beschreibung / Manifestation**                       **Auslöser / Indikatoren**                     **Auswirkung**                             **P**     **S**      **R**        **Gegenmaßnahmen (präventiv)**                                                                   **Contingency (Notfallplan)**                                   **Owner**   **Status**   **Horizont**
  -------- -------------------------------------------- ------------------------------------------------------ ---------------------------------------------- ------------------------------------------ --------- ---------- ------------ ------------------------------------------------------------------------------------------------ --------------------------------------------------------------- ----------- ------------ --------------
  R‑01     **Latenz \> 3 s**                            Inferenz auf schwachen CPUs überschreitet p95‑Ziel     Testläufe \>3 s, thermales Throttling          Schlechte UX, Demo‑Eindruck leidet         mittel    hoch       **hoch**     INT8‑Quantisierung, 224px Input, ONNX Runtime, Heatmap async                                     Fallback: Ergebnis ohne Heatmap, Hinweis „Gerät langsam"        Tech Lead   offen        **H**

  R‑02     **Accuracy \< 80 %**                         Validierung im Hackathon‑Datensatz bleibt unter Ziel   Domain Shift, zu kleiner Datensatz             Glaubwürdigkeit leidet, schlechtere Demo   mittel    hoch       **hoch**     Transfer‑Learning mit geeigneter Basis (Food‑Model), Data Augmentations, einfache Kalibrierung   Kommunizieren als MVP, Heatmap + Confidence erhöhen Vertrauen   ML Lead     offen        **H**

  R‑03     **FL‑Runde \> 10 s**                         Simulierte Clients + Aggregation dauern zu lange       Zu große Deltas, zu viele Steps                Demo wirkt träge, wenig „Aha"              mittel    mittel     **mittel**   LoRA/Adapter‑Deltas, wenige lokale Steps, Client Sampling 10--20 %                               Live auf 3--5 Clients reduzieren, Metriken vorpuffern           FL Lead     offen        **H**

  R‑04     **Live‑Demo bricht ab**                      Netzwerk/Hardware fällt während Pitch aus              WLAN‑Ausfall, Laptop‑Hänger                    Präsentation gefährdet                     mittel    hoch       **hoch**     Offline‑First pflegen, Demo‑Skript üben, lokale Simulation, Akku voll                            **Backup‑Video** + Screenshots, 2. Gerät als Hot‑Standby        PM          offen        **H**

  R‑05     **Kein Lebensmittel erkennbar**              Viele Bilder mit „no_food_detected"                    Unschärfe/Beleuchtung                          Frust, falscher Eindruck                   mittel    mittel     **mittel**   Robustere Preprocessing‑Checks, klare UI‑Hinweise zur Aufnahme                                   Auto‑Retry mit mehr Licht‑Hinweis, Beispielbild anzeigen        UX          offen        **H**

  R‑06     **Datenschutzverletzung durch Fehlkonfig**   Unbeabsichtigter Bild‑Upload, Logs mit PII             Falsche Endpoints, Debug‑Logs                  Reputationsschaden                         niedrig   **hoch**   **hoch**     Kein Bild‑Endpoint, Log‑Scrubber, Security‑Checkliste, TLS erzwingen                             Sofortiger Build‑Rollback, Audit, Statement                     Security    offen        **H**

  R‑07     **FL‑Poisoning**                             Böswillige Updates manipulieren globales Modell        Offene Teilnahme, fehlende Plausibilisierung   Accuracy‑Drop, Backdoors                   niedrig   hoch       **mittel**   Client Sampling, Clipping, einfache Ausreißer‑Checks (Loss/Norm)                                 Runde verwerfen, Version rollback                               FL Lead     offen        **K**

  R‑08     **Privacy‑Leak via Gradienten**              Rückschluss auf Trainingsdaten aus Deltas              Modellinversion in Theorie                     Datenschutzbedenken                        niedrig   hoch       **mittel**   DP‑Rauschen σ, Clipping; Teilnahme nur Opt‑in                                                    DP standardmäßig aktivieren, Info‑Text                          Security    offen        **K**

  R‑09     **Modell‑Swap fehlschlägt**                  Defekter Download/Hash, Inkompatibilität               Abbruch beim Laden                             App nicht nutzbar                          niedrig   mittel     niedrig      Hash‑Verify, atomarer Swap, Kompat‑Check (Opset)                                                 Rollback auf v‑1                                                Tech Lead   offen        **K**

  R‑10     **Lizenz/Datensatz‑Compliance**              Datensätze/Icons nicht lizenziert                      Unklare Herkunft                               Rechtliches Risiko                         niedrig   hoch       **mittel**   Nur frei lizenziert, Lizenzdateien beilegen, Credits                                             Entfernen, ersetzen, Nachlizenzierung                           PM          offen        **H**

  R‑11     **Energieverbrauch / Akku**                  On‑device Fine‑Tuning leert Akku                       Lange Sessions                                 Abbruch, negatives Feedback                mittel    mittel     mittel       Steps begrenzen, train nur am Strom / per Toggle                                                 Fine‑Tuning default off im Demo                                 FL Lead     offen        **K**

  R‑12     **Bias/Datensatzlücken**                     Bestimmte Lebensmittel/Kontexte fehlen                 Starkes Domain Shift                           Falsche Ergebnisse                         mittel    mittel     mittel       Kuratierte MVP‑Klassen, Augmentation, Klartext‑Disclaimer                                        Feedback sammeln, Nachtrainieren                                ML Lead     offen        **K**

  R‑13     **Registry‑Korruption**                      Artefakte/Metadaten inkonsistent                       File‑Locking, Schreibfehler                    Keine Updates möglich                      niedrig   mittel     niedrig      Write‑Temp→Move, Version‑File, Backups                                                           Lokaler Fallback, v‑1 weiter nutzen                             DevOps      offen        **K**

  R‑14     **TLS‑Fehlkonfig**                           Zertifikat/Port falsch                                 4xx/Handshake‑Fehler                           FL‑Runden scheitern                        niedrig   mittel     niedrig      Self‑signed korrekt, cert‑Pfad via ENV, E2E‑Test                                                 HTTP‑Fallback nur in Demo‑Offline                               Security    offen        **H**

  R‑15     **Adversarial/Sticker**                      Gezielt manip. Bilder täuschen Modell                  Selten im Alltag                               Falsche Klassifikation                     niedrig   mittel     niedrig      Strong Augmentations, Conf‑Thresholds                                                            Hinweis „Bei Zweifel: Geruch/Verfallsdatum prüfen"              ML Lead     akzeptiert   **M**

  R‑16     **Team/Time‑Risk**                           Wenig Ressourcen, harte Deadline                       Ausfall, Mehraufwand                           MVP unvollständig                          mittel    hoch       **hoch**     Scope strikt (MVP), Daily Sync, klare Rollen                                                     Nicht‑Kern‑Features streichen (CO₂, Gamification)               PM          offen        **H**

  R‑17     **App‑Store/Packaging**                      Mobile Packaging dauert                                Signaturen/Policies                            Verzögerung                                mittel    mittel     mittel       PWA/Browser für MVP, später native                                                               Demo im Browser                                                 PM          offen        **H**

  R‑18     **Health/Safety‑Missbrauch**                 Nutzer verlässt sich blind auf App                     Falsches Essen → Übelkeit                      Image‑Schaden                              niedrig   hoch       **mittel**   **Disclaimer**: „Kein Ersatz für Sinne/Datum", Confidence anzeigen                               UX‑Hinweis bei „grenzwertig" + Tipps                            UX          offen        **H**

  R‑19     **Containergröße/Cold‑Start**                Images zu groß → langsamer Start                       Viele Dependencies                             Demo verspätet                             mittel    mittel     mittel       Multi‑stage Build, Slim‑Base, Wheels‑Cache                                                       Vorab warm starten                                              DevOps      offen        **H**

  R‑20     **Observability lückenhaft**                 Keine Metriken in Demo                                 Keine Transparenz                              Jury überzeugt schwerer                    mittel    mittel     mittel       Dashboard‑Kacheln (Accuracy, Runde, Latenz)                                                      Statisches „Letzte Runde"-Paneel                                PM          offen        **H**
  -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

**Anmerkungen zu Security‑/FL‑Sonderrisiken**

- **Poisoning** (R‑07): Robustere Aggregation (Median/Krum) *nach* Hackathon denkbar.

- **Inversions/Leakage** (R‑08): Differential Privacy + Clipping und Opt‑in setzen starkes Signal.

- **Secure Aggregation**: im MVP optional; kann R‑07/R‑08 weiter senken (Performance‑Trade‑off).

## 12.3 Technische Schulden (Debt Register)

  ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **ID**   **Bereich**      **Schuldenbeschreibung**                          **Ursache**    **Auswirkung/Risiko**                 **Workaround (jetzt)**      **Behebungsschritte**                         **Aufwand**   **Priorität**   **Zielversion**
  -------- ---------------- ------------------------------------------------- -------------- ------------------------------------- --------------------------- --------------------------------------------- ------------- --------------- -----------------
  TD‑01    Security         **Nur Bearer‑Token**, kein OIDC/mTLS              MVP‑Tempo      Auth schwächer, Schlüsselmanagement   Secret aus ENV, kurze TTL   OIDC Provider integrieren, mTLS für Clients   2--4 PT       hoch            v0.2

  TD‑02    Privacy          **Secure Aggregation fehlt**                      Komplexität    Pot. Metadaten‑Leak                   DP+Clipping aktiv           SA‑Lib evaluieren, Median/Krum optional       5--8 PT       mittel          v0.3

  TD‑03    Explainability   Heatmap ohne Budget‑Limiter                       Einfachheit    CPU‑Spikes, Latenz                    Async‑Toggle                Rate‑Limit & Batch‑Size deckeln               1--2 PT       mittel          v0.2

  TD‑04    Tests            E2E‑/Lasttests rudimentär                         Zeitdruck      Regressionsrisiko                     Manuelle Smoke‑Tests        Pytest E2E + Load‑Sim in CI                   3--5 PT       hoch            v0.2

  TD‑05    CI/CD            Keine Gate‑Policy für Modell‑Release              Fokus Demo     Schlechte Version live möglich        Manuelle Freigabe           Accuracy/Latenz Gates in CI                   2--3 PT       hoch            v0.2

  TD‑06    Data Ops         Kein DVC/MLflow Tracking                          MVP            Repro‑Lücken                          Readme + Ordnerdisziplin    DVC + MLflow/Weights&Biases                   4--6 PT       mittel          v0.3

  TD‑07    Registry         Filesystem ohne Checksums‑Index                   Einfachheit    Korruptionsrisiko                     Hash beim Swap              Index.json + GC + Backup                      2--3 PT       mittel          v0.2

  TD‑08    UX/A11y          Keine WCAG‑Prüfung                                Zeit           Barrieren möglich                     Kontrast/Farbcode „ok"      Schnelltest + Screenreader‑Labels             1--2 PT       mittel          v0.2

  TD‑09    i18n             Nur Deutsch/Englisch hartkodiert                  Tempo          Aufwand bei Intl‑Rollout              config.py Texte             i18n‑Layer (gettext)                          2--3 PT       niedrig         v0.3

  TD‑10    Mobile           Keine native App/Bundling                         MVP Web        Kein Store‑Rollout                    PWA nutzen                  Capacitor/Flutter Pfad klären                 5--10 PT      mittel          v0.4

  TD‑11    Perf             Kein automatisches Quant‑Pipeline                 Manuell        Inkonsistente Artefakte               One‑off Skript              Make‑Targets: export→quant→verify             2--3 PT       hoch            v0.2

  TD‑12    Logging          Uneinheitliches Error‑Schema                      Prototyping    Diagnose erschwert                    Minimal Codes               Fehler‑Taxonomie + JSON Logs                  1--2 PT       mittel          v0.2

  TD‑13    FL               Keine robuste Ausreißer‑Detektion                 Fokus Demo     Angriffsfläche                        Clip+Loss‑Filter            z‑Score/Norm‑Filter, Median                   3--4 PT       mittel          v0.3

  TD‑14    Security         Threat‑Model fehlt (STRIDE)                       Zeit           Blind Spots                           Checkliste                  Mini‑TM‑Workshop + Issues                     1--2 PT       hoch            v0.2

  TD‑15    Build            Docker‑Images zu groß                             Default Base   Cold‑Start langsam                    Pre‑warm                    Multi‑stage + Slim, Cache                     2--3 PT       mittel          v0.2

  TD‑16    Observability    Kein Prom/OTel Export                             MVP            Geringe Sichtbarkeit                  Streamlit‑Kacheln           Prom Exporter + Grafana (cloud)               3--4 PT       mittel          v0.3

  TD‑17    Error‑UX         Keine Offline‑Banner/Retry‑Policy                 Fokus Flow     Verwirrung bei FL                     Snackbar‑Hinweis            Globaler Offline‑Banner + Retry               1--2 PT       mittel          v0.2

  TD‑18    Legal            Keine formale DPIA/Datenschutzhinweise Langform   Zeit           Compliance‑Lücke                      Kurzinfo in UI              DPIA‑Light + Langtext verlinken               2--3 PT       hoch            v0.2

  TD‑19    Safety           Kein standardisierter Disclaimer‑Text             UX             Haftungsrisiko                        Einfache Note               Juristisch geprüfter Text                     1 PT          hoch            v0.2

  TD‑20    Datasets         Unvollständige Klassenabdeckung                   MVP            Bias/Fehler                           Kuratierte Liste            Datensatzplan v0.2 → v0.3                     3--6 PT       mittel          v0.3
  ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

**PT = Personentage (grobe Schätzung)**

## 12.4 Maßnahmenplan (Risk Burndown)

### Sofort (Hackathon‑kritisch, H)

- **R‑01 Latenz:** Quantisierung aktiv, Input 224px, Heatmap async (Gate in CI).

- **R‑02 Accuracy:** Transfer‑Learning finalisieren, Val‑Set messen, Confidence anzeigen.

- **R‑04 Live‑Demo:** **Backup‑Video** produzieren, Offline‑Script, 2. Gerät bereit.

- **R‑06 Datenschutz:** Endpoints prüfen (kein Bild‑Upload), TLS erzwingen, Logs ohne PII.

- **R‑14 TLS:** Zertifikate/Ports testen, Fallback‑Plan.

- **R‑18 Safety‑Disclaimer:** Prominent im UI (insb. bei „grenzwertig").

- **TD‑04/05/11/14/18/19:** Minimal‑CI (Lint/Unit/Infer‑Smoke), Model‑Gate, Threat‑Check, Disclaimer, Quant‑Skript.

### Kurzfristig (≤ 4 Wochen, K)

- **R‑07/08 FL‑Robustheit/Privacy:** Clipping + DP standardisieren, einfache Ausreißer‑Checks.

- **R‑09 Modell‑Swap:** Hash‑Index + atomarer Replace + Rollback Test.

- **TD‑01 Auth‑Härtung:** OIDC/mTLS Konzept, Token‑Rotation.

- **TD‑07 Registry‑Index/Backup:** index.json, GC‑Routine, nightly backup.

- **TD‑12/17 Error/Offline‑UX:** Einheitliche Fehlercodes, Banner, Retry‑Policy.

- **TD‑08 A11y‑Quickcheck:** Kontraste, Aria‑Labels.

### Mittelfristig (≤ 3 Monate, M)

- **R‑12 Bias:** Datensatz‑Erweiterung, aktive Lernstrategie.

- **TD‑02/06/13/16:** Secure Aggregation‑Pilot, DVC/MLflow, robuste Ausreißer‑Erkennung, Prom/OTel.

- **TD‑10 Mobile‑Packaging:** PWA→Capacitor/Flutter Pfad.

## 12.5 Risiko‑Indikatoren & Monitoring

- **Latenz‑Indikatoren:** p95 Inferenzzeit, CPU‑Load, Heap‑Nutzung.

- **Quality‑Indikatoren:** val_acc/val_loss pro Runde, ΔAccuracy.

- **Security‑Indikatoren:** TLS‑Handshake‑Fehler, abgelehnte Requests, Log‑Scanner (PII‑Filter).

- **FL‑Integritätsindikatoren:** Verteilung der Update‑Normen, Loss‑Ausreißer pro Client.

- **Demo‑Gesundheit:** Aggregator‑Round‑Timer, Registry‑Version, Client‑Anzahl.

## 12.6 Abnahmekriterien (Hackathon)

- **Performance:** p95 ≤ 3 s (Edge), FL‑Runde ≤ 10 s (Simulation).

- **Genauigkeit:** Top‑1 Accuracy ≥ 80 % im Hackathon‑Val‑Set.

- **Privacy:** Kein Rohbild‑Traffic; TLS erzwungen; Opt‑in/out vorhanden.

- **Demo‑Robustheit:** Backup‑Video, Offline‑Skript, Live‑Dashboard (Accuracy/Runden).

- **Doku/Compliance:** Disclaimer sichtbar, Kurz‑Datenschutztext, Lizenzen/Assets sauber.

## Checkliste -- Hackathon Generalprobe (FreshLens)

**Ziel:** Innerhalb von max. 30 Minuten vor dem Pitch muss klar sein, dass die Demo funktioniert, alle Kernaussagen sitzen und es keine bösen Überraschungen gibt.

## A. Technische Funktionsprüfung

  --------------------------------------------------------------------------------------------------
  **Punkt**                           **Prüfen**                                            **OK**
  ----------------------------------- ----------------------------------------------------- --------
  **Internet / WLAN stabil?**         Falls online-Demo. Alternativ: Offline-Demo bereit.   ☐

  **Aggregator läuft?**               Logs zeigen Round started, erreichbar via API.        ☐

  **Model Registry erreichbar?**      GET latest liefert Version, Hash passt.               ☐

  **Client-App startet fehlerfrei**   Keine Exceptions im Log; UI lädt in \<3 s.            ☐

  **Fotoaufnahme + Klassifikation**   p95 ≤ 3 s; plausibles Label.                          ☐

  **Heatmap optional**                Aktivierbar, async, Ergebnis plausibel.               ☐

  **Feedback-Button**                 „Stimmt nicht" + Korrektur speicherbar.               ☐

  **FL-Runde Simulation**             3--5 Clients, Runde ≤ 10 s, Accuracy-Anzeige.         ☐

  **Keine Rohbild-Transfers**         Netzwerktrace: nur Deltas/Metriken.                   ☐

  **Backup-Video**                    Lokal abspielbar, zeigt wichtigsten Flow.             ☐
  --------------------------------------------------------------------------------------------------

## B. Story & Pitch

  -------------------------------------------------------------------------------------------------------
  **Punkt**                  **Prüfen**                                                          **OK**
  -------------------------- ------------------------------------------------------------------- --------
  **Elevator Pitch sitzt**   „Wir sparen Essen -- und eure Daten bleiben privat" in \<15 s.      ☐

  **Motivation klar**        Lebensmittelverschwendung + Datenschutz → starke Verbindung.        ☐

  **Storyline flüssig**      Einleitung → Problem → Lösung → Demo → Impact → Ausblick.           ☐

  **Impact-Zahlen parat**    1 Mrd. Tonnen Abfall/Jahr, CO₂-Ersparnis.                           ☐

  **Demo-Skript geübt**      Wer klickt? Wer redet? Kein Herumprobieren.                         ☐

  **Fragen antizipiert**     Technisch: FL, Privacy, Genauigkeit; Business: Zielgruppe, Markt.   ☐
  -------------------------------------------------------------------------------------------------------

**C. Backup-Plan**

  ------------------------------------------------------------------------------------
  **Punkt**                  **Prüfen**                                       **OK**
  -------------------------- ------------------------------------------------ --------
  **Offline-Demo möglich**   Aggregator/Registry lokal, Clients im Compose.   ☐

  **Screenshots im Deck**    Für jeden Schritt ein Screenshot.                ☐

  **Backup-Gerät**           Laptop/Tablet mit identischer Umgebung.          ☐

  **Fallback-Video**         2--3 min, Fullscreen-ready, Audio getestet.      ☐
  ------------------------------------------------------------------------------------

## D. Finales Paket für Devpost

  ---------------------------------------------------------------------------------------------------
  **Punkt**                      **Prüfen**                                                  **OK**
  ------------------------------ ----------------------------------------------------------- --------
  **Code im Repo vollständig**   Readme, Lizenz, Build-Instruktionen.                        ☐

  **Architektur-Doku**           PDF/Markdown, Diagramme.                                    ☐

  **Demo-Video**                 \<3 min, klare Story, Untertitel empfohlen.                 ☐

  **Screenshots**                Für Devpost-Gallery optimiert.                              ☐

  **Lizenz-Check**               Keine urheberrechtlich geschützten Assets ohne Erlaubnis.   ☐

  **Team-Credits**               Alle Mitwirkenden benannt.                                  ☐
  ---------------------------------------------------------------------------------------------------

# 14. Glossar -- FreshLens

Einheitliche Definitionen der wichtigsten Begriffe und Abkürzungen im Projekt.

  -----------------------------------------------------------------------------------------------------------------------------------------------------------
  **Begriff**                     **Definition**
  ------------------------------- ---------------------------------------------------------------------------------------------------------------------------
  **Accuracy (Top-1)**            Anteil der Bilder, deren vorhergesagte Klasse exakt der wahren Klasse entspricht.

  **Aggregator (FL)**             Zentrale Komponente, die Modell-Updates (Deltas) von Clients sammelt und zu einem globalen Modell aggregiert.

  **CO₂-Estimator**               Modul oder Service, der auf Basis der Lebensmittelklasse und Menge den vermiedenen CO₂-Ausstoß schätzt.

  **Confidence Score**            Maß für die Sicherheit des Modells in seiner Vorhersage, zwischen 0 und 1.

  **Data Layer**                  Schicht der Anwendung, die persistente Daten wie Modelle, Konfigurationen oder Feedback speichert.

  **Delta (FL)**                  Unterschied zwischen lokal trainiertem Modell und Basisversion, übertragen statt Rohdaten.

  **DPIA**                        Data Protection Impact Assessment (Datenschutz-Folgenabschätzung).

  **Edge-Inferenz**               Ausführung des ML-Modells direkt auf dem Endgerät (Client) statt auf einem Server.

  **Explainability / Grad-CAM**   Verfahren zur Visualisierung relevanter Bildbereiche, die zur Klassifikation beitragen.

  **Federated Learning (FL)**     Verteilte Trainingsmethode, bei der nur Modell-Updates (Deltas) übertragen werden, nicht die Trainingsdaten selbst.

  **Flower (flwr)**               Open-Source-Framework für Federated Learning in Python.

  **Heatmap**                     Farbliche Überlagerung auf einem Bild, die anzeigt, welche Regionen für die Entscheidung wichtig waren.

  **Inference**                   Ableitung einer Vorhersage durch ein trainiertes Modell.

  **Int8-Quantisierung**          Technik zur Modellkompression, die Gewichte von 32-Bit auf 8-Bit reduziert, um Speicher und Laufzeit zu optimieren.

  **LoRA**                        Low-Rank Adaptation -- Methode zum Training kleiner Adapter-Module statt des gesamten Modells.

  **MVP**                         Minimum Viable Product -- minimale funktionsfähige Version einer Anwendung.

  **ONNX**                        Open Neural Network Exchange -- standardisiertes Modellformat für den plattformübergreifenden Einsatz.

  **ONNX Runtime**                Performante Laufzeitumgebung für ONNX-Modelle, optimiert für verschiedene Hardware.

  **Opt-in / Opt-out**            Mechanismus, mit dem Nutzer:innen die Teilnahme am FL aktivieren bzw. deaktivieren können.

  **p95 (95-Perzentil)**          Wert, unterhalb dessen 95 % der gemessenen Ergebnisse liegen (z. B. Inferenzzeit).

  **PWA**                         Progressive Web App -- Web-App, die offline-fähig ist und sich wie eine native App verhält.

  **Registry**                    Speicher/Verwaltung für Modellartefakte und deren Metadaten.

  **Round (FL)**                  Zyklus im Federated Learning, in dem alle ausgewählten Clients Updates liefern und das globale Modell neu berechnet wird.

  **Secure Aggregation**          Kryptographische Technik, um Modell-Updates so zu aggregieren, dass der Server keine Einzelbeiträge einsehen kann.

  **Streamlit**                   Python-Framework zur schnellen Erstellung interaktiver Web-Apps für Daten- und ML-Projekte.

  **TLS**                         Transport Layer Security -- Protokoll zur gesicherten Datenübertragung im Internet.
  -----------------------------------------------------------------------------------------------------------------------------------------------------------
