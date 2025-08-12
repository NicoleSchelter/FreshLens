Template
Januar 2023

Über arc42
arc42, das Template zur Dokumentation von Software- und Systemarchitekturen.
Template Version 8.2 DE. (basiert auf AsciiDoc Version), Januar 2023
Created, maintained and © by Dr. Peter Hruschka, Dr. Gernot Starke and contributors. Siehe .
Diese Version des Templates enthält Hilfen und Erläuterungen. Sie dient der Einarbeitung in arc42 sowie dem Verständnis der Konzepte. Für die Dokumentation eigener System verwenden Sie besser die plain Version.
# 1. Einführung und Ziele
## Projektname
FreshLens – Federated Food Freshness Detection
## 1.1 Motivation
Jährlich werden weltweit über 1 Milliarde Tonnen Lebensmittel verschwendet. Ein erheblicher Anteil davon entsteht, weil Verbraucher:innen unsicher sind, ob ein Lebensmittel noch genießbar ist. Aus Vorsicht wird es entsorgt – selbst wenn es noch essbar wäre.
Gleichzeitig steigt das Bewusstsein für Nachhaltigkeit, Ressourcenschonung und CO₂-Reduktion.
Die Herausforderung: Eine Lösung bereitzustellen, die verlässlich, einfach und datenschutzfreundlich den Frischezustand erkennt – ohne dass private Bilder sensibler Haushaltsinhalte in externe Clouds hochgeladen werden müssen.

## 1.2 Vision
FreshLens ermöglicht es Nutzer:innen, durch ein einfaches Foto den Frischegrad von Lebensmitteln zu bestimmen.
Mithilfe von Federated Learning lernt das System aus den Erfahrungen aller Nutzer:innen, ohne dass Rohbilder das Gerät verlassen.
Die Lösung ist so konzipiert, dass sie auf Smartphones, Tablets oder im Browser funktioniert, mit minimalem Bedienaufwand und maximalem Datenschutz.

## 1.3 Ziele
Primäre Ziele (Hackathon-MVP)
Lebensmittelerkennung per Foto – Klassifikation in frisch, grenzwertig oder verdorben.
Datenschutzfreundliche Modellverbesserung – Training ausschließlich lokal, Übermittlung nur von Modell-Updates (keine Bilder).
Einfache Bedienbarkeit – „Ein Foto – eine Antwort“; keine komplizierten Formulare oder Konfigurationen.
Schnelle Rückmeldung – Ergebnisanzeige innerhalb von max. 3 Sekunden (Inference).
Federated-Learning-Demo – Simulation mehrerer Clients und Aggregation im Hackathon-Setup.
Sekundäre Ziele (optional, wenn Zeit im Hackathon)
Explainable AI – Markierung der Bildbereiche, die zur Entscheidung beigetragen haben (Heatmap).
Tipps zur Vermeidung von Verschwendung – Rezeptideen oder Lagerungshinweise bei grenzwertig.
Gamification – Punkte oder CO₂-Einsparungsanzeige zur Nutzerbindung.
Offline-Funktionalität – Klassifikation auch ohne Internet möglich.
Skalierbarkeit – Architektur so gestalten, dass sie in Cloud-Umgebungen für tausende Nutzer:innen skaliert werden kann.
Geschäftliche Ziele:
Gesellschaftlicher Impact: Verringerung von Lebensmittelabfällen → CO₂-Einsparungen und Kostenreduktion.
Marktpotenzial: Niederschwelliger Zugang für Endnutzer:innen (App-Download, sofortige Nutzung ohne Registrierungspflicht).
Technologieführerschaft: Demonstration von Federated Learning in einem alltagsrelevanten, leicht verständlichen Use-Case.
Partnerschaftspotenzial: Anschlussfähigkeit an NGOs, Supermärkte, Lieferdienste, Nachhaltigkeitsinitiativen.
Skalierbarkeit: Internationale Ausweitung bei gleichbleibend hohem Datenschutzstandard.
## 1.4 Nicht-Ziele (Explizite Abgrenzung)
Vollständige Lebensmittel-Datenbank für alle denkbaren Produkte (nur ausgewählte Kategorien für Hackathon).
Hochpräzise Qualitätsanalyse auf molekularer Basis (kein Labor-Ersatz, nur visuelle Erkennung).
Integration mit Kassensystemen oder Smart-Kühlschränken (mögliche spätere Erweiterung).
Vollautomatische Lagerbestandsverwaltung (mögliche spätere Erweiterung).
## 1.5 Erfolgsfaktoren für das Hackathon-Projekt
Storytelling-Faktor – Anschauliche Demo, die Jury sofort versteht („Wir sparen Essen – und eure Daten bleiben privat“).
Technische Glaubwürdigkeit – Funktionierendes End-to-End-System, das sowohl lokale Inferenz als auch FL-Aggregation zeigt.
Visuelle Darstellung – Klare UI mit Ergebnisanzeige, Fortschrittsanzeige des Modells, evtl. Heatmaps.
Nutzerzentrierung – Minimaler Aufwand für Endnutzer:innen, maximaler Nutzen.
Nachhaltigkeitsbezug – Messbarer ökologischer Effekt als Impact-Argument.
## Aufgabenstellung
Kurzbeschreibung
Das Projekt FreshLens – Federated Food Freshness Detection soll eine leicht nutzbare Anwendung bereitstellen, mit der Privatpersonen den Frischezustand von Lebensmitteln durch ein einziges Foto ermitteln können.
Das System kombiniert Computer Vision und Federated Learning (FL), um die Erkennungsmodelle durch die Erfahrungen aller Nutzer:innen stetig zu verbessern – ohne dass Rohbilder das jeweilige Endgerät verlassen.
Der Fokus des Hackathon-MVPs liegt auf einer funktionierenden End-to-End-Demo, die sowohl lokale Inferenz als auch FL-Aggregation simuliert und in einer klaren Benutzeroberfläche präsentiert wird.
Treibende Kräfte
Ökologische Motivation: Reduktion von Lebensmittelabfällen → CO₂-Einsparung und Ressourcenschonung.
Technologische Innovation: Demonstration von Federated Learning in einem alltagsnahen Use-Case.
Datenschutz: Vermeidung jeglicher Übertragung sensibler Haushaltsbilder in zentrale Clouds.
Nutzerfreundlichkeit: Niederschwellige Bedienung – „Foto aufnehmen, Antwort erhalten“.
Hackathon-Mehrwert: Hoher „Storytelling-Faktor“ für Jury und Publikum.
Fachliche Kernaufgabe
Lebensmittelerkennung – Klassifikation in frisch, grenzwertig oder verdorben anhand eines Smartphone- oder Webkamera-Fotos.
Lokale Modellanpassung – Kurzes, on-device Training anhand der Nutzerinteraktion (z. B. Bestätigung/Korrektur des Ergebnisses).
FL-Aggregation – Serverseitige Zusammenführung von Modell-Updates mehrerer Clients zur globalen Modellverbesserung.
Ergebnisanzeige – Sofortige visuelle Rückmeldung inkl. optionaler Heatmap zur Erklärbarkeit.
Simulation – Demonstration des FL-Prozesses im Hackathon über mehrere simulierte Clients.
Abgrenzung
Keine vollständige Abdeckung aller Lebensmitteltypen – Fokus auf eine begrenzte, im Hackathon realistisch umsetzbare Auswahl (z. B. Obst und Gemüse).
Keine chemisch/biologisch fundierte Qualitätsanalyse – ausschließlich visuelle Beurteilung.
Keine Integration mit Kassensystemen, Smart-Kühlschränken oder Lieferdiensten im MVP.
Form
Umsetzung: Web-App oder Mobile-App mit einfacher UI, FL-Server (lokal oder in der Cloud), vordefinierter Bilddatensatz für das initiale Modell.
Technologie-Stack (geplant):
Frontend/UI: Streamlit oder Flutter (je nach Teamressourcen)
CV/ML: PyTorch oder TensorFlow + Transfer Learning
FL: Flower oder TensorFlow Federated
Backend: Python-Server mit Aggregationslogik
Optionale Explainable AI: Grad-CAM oder ähnliche Methoden
Referenz zu Zielen: Primäre und sekundäre Ziele gemäß Abschnitt 1.3.
Verweis auf Anforderungsdokumente
Kapitel 1 – Einführung und Ziele (dieses Dokument)
Hackathon-Checkliste & MVP-Definition (separate Datei, Version 0.1, Ablageort: /docs/hackathon_mvp.md)
Modell- und Datensatzbeschreibung (in Vorbereitung, Stand: Hackathon-Start).


## Qualitätsziele
Die folgenden Qualitätsziele beschreiben den angestrebten Zustand von FreshLens im Hackathon-MVP und bilden die Basis für die Architektur- und Implementierungsentscheidungen.
Sie sind priorisiert (🟢 hoch, 🟡 mittel, 🟠 niedrig) und soweit möglich mit Konkretisierungen versehen, um die Überprüfbarkeit zu gewährleisten.



## Stakeholder
# Randbedingungen

# Kontextabgrenzung
Inhalt
Die Kontextabgrenzung grenzt das System gegen alle Kommunikationspartner (Nachbarsysteme und Benutzerrollen) ab. Sie legt damit die externen Schnittstellen fest und zeigt damit auch die Verantwortlichkeit (scope) Ihres Systems: Welche Verantwortung trägt das System und welche Verantwortung übernehmen die Nachbarsysteme?
Differenzieren Sie fachlichen (Ein- und Ausgaben) und technischen Kontext (Kanäle, Protokolle, Hardware), falls nötig.
Motivation
Die fachlichen und technischen Schnittstellen zur Kommunikation gehören zu den kritischsten Aspekten eines Systems. Stellen Sie sicher, dass Sie diese komplett verstanden haben.
Form
Verschiedene Optionen:
Diverse Kontextdiagramme
Listen von Kommunikationsbeziehungen mit deren Schnittstellen
Siehe  in der online-Dokumentation (auf Englisch!).
## Fachlicher Kontext
6.1 Fachlicher Kontext (Blackbox-Sicht)
Kurzbeschreibung:
FreshLens nimmt ein Lebensmittel-Foto entgegen, liefert eine Klassifikation (frisch / grenzwertig / verdorben), optional Confidence & Heatmap, und sammelt Feedback/Korrekturen. Für die Modellverbesserung sendet der Client federated Updates (keine Bilder) an einen FLAggregator, der diese aggregiert und ein neues globales Modell bereitstellt.
6.1.1 Kontextdiagramm (fachlich, textuell)

[Endnutzer:in]
| Foto, Feedback, Opt-in/out
v
[FreshLens-App (Client)]  <------------------------------+
| Klassifikation, Confidence, Heatmap, Tipps          |
+---- federierte Updates (ohne Bilder) -------------->|
v
[FL-Aggregator]
|
Globales Modell, Metriken, Schema-Patches
v
[Modell-/Schema-Registry]

Optionale Nachbarsysteme:
[Tipps/Rezepte-Service]  <->  [FreshLens-App]   (Eingabe: Klasse/Zustand; Ausgabe: Tipps)
[CO₂-Rechner]            <->  [FreshLens-App]   (Eingabe: Kategorie/Menge; Ausgabe: CO₂-Äquivalent)
6.1.2 Kommunikationsbeziehungen (fachlich)
Hinweis: Für den Hackathon ist es zulässig, Tipps/Rezepte und CO₂Rechner als statische Tabellen/Heuristiken in der App zu hinterlegen (kein externer Dienst nötig).
## Technischer Kontext
### Technische Schnittstellen (Kanäle, Protokolle, Medien)
### Mapping: fachliche ↔ technische Schnittstellen
## 6.3 Verantwortlichkeiten (Scope)

## 6.4 Annahmen & Abgrenzungen (für den Hackathon)
Fotos bleiben lokal. Es gibt keine ServerSchnittstelle für BildUpload.
FLDemo via Simulation. Mehrere ClientInstanzen werden auf einem oder wenigen Geräten simuliert.
Offline first. Klassifikation funktioniert ohne Netzwerk; FL nur bei Verbindung.
Optionale Dienste (Tipps/Rezepte, CO₂) können statisch implementiert werden, um Abhängigkeiten zu minimieren.
Modellformate. Ein vortrainiertes, kompaktes CVModell (z. B. ONNX/PT, ≤100 MB) wird verwendet; Quantisierung erlaubt.
Keine PII. Weder Server noch Aggregator speichern personenbezogene Daten; Telemetrie ist optional und strikt PIIfrei.
# Lösungsstrategie
## 7.1 Architekturleitlinien (Guiding Principles)
PrivacybyDesign & FLfirst: Rohbilder verlassen nie das Endgerät (Q2). Federated Learning (FL) ist Standardpfad, nicht Addon.
„OneClick“-UX: Minimale Interaktion, schnelle Rückmeldung (Q1, Q4).
Strikte Schichten: UI ↔ Logic ↔ Service ↔ Data, klare Schnittstellen (Q5).
EdgeInferenz: Ergebnis lokal, FL asynchron (Q4, Q7).
Messbar & erklärbar: Accuracy-, Latenz und HeatmapMetriken sichtbar (Q3, Q8).
Container & Cloudready: Alles dockerisierbar, aber HackathonDemo läuft lokal (Q6, Randbed.).
## 7.2 Technologieentscheidungen (What & Why)
UI/Frontend
Entscheidung: Streamlit für MVP (Web, schnell prototypisierbar).
Begründung: Minimale Reibung im Hackathon, gute DemoTauglichkeit (Q1).
Alternativen: React/Next.js, Flutter/React Native.
Konsequenz: Weniger Kontrolle über komplexes MobileUI – akzeptabel für MVP.
CV/MLStack
Entscheidung: PyTorch + TorchVision (Training/Feintuning), Export nach ONNX für leichte EdgeInferenz.
Begründung: Schnelles TransferLearning, breites Ökosystem, ONNXRuntime performant (Q4, Q5).
Alternativen: TensorFlow/TFLite.
Konsequenz: Ein ONNXExportSchritt mehr; dafür sehr portable Inferenz.
Federated Learning
Entscheidung: Flower (FLwr) als FLFramework (Client/Server), Aggregation FedAvg.
Begründung: Einfache API, gute Demos, rasch simulierbar (Q6, Randbed.).
Alternativen: TensorFlow Federated, PySyft.
Konsequenz: Erstes Ziel: DemoTauglichkeit; Secure Aggregation optional.
Explainable AI
Entscheidung: GradCAM (oder GradCAM++) auf EdgeInferenz.
Begründung: DefactoStandard, anschauliche Heatmaps (Q8).
Alternativen: Occlusion, LIME/SHAP (langsamer/überdimensioniert).
Konsequenz: Zusätzlicher Compute; optional per Toggle.
Modellkompression
Entscheidung: PostTrainingQuantisierung (INT8) + ggf. Pruning.
Begründung: Ziel ≤ 100 MB, schnellere Inferenz (Q4).
Alternativen: QAT (aufwändiger).
Konsequenz: Leichter AccuracyTradeoff; durch FL kompensierbar.
Artefakt/ModelRegistry
Entscheidung: Datei/S3kompatible Ablage (lokal, optional MinIO).
Begründung: Einfache Versionierung, CloudPfad offen (Q6).
Alternativen: MLflow Model Registry.
Konsequenz: Manuelles, aber leichtgewichtiges Versioning im MVP.
Deployment
Entscheidung: DockerCompose Profile: client, aggregator, registry.
Begründung: Klarer DemoPfad + CloudReadiness (Q6).
Konsequenz: GPU optional; CPUFallback aktiviert.
## 7.3 TopLevelZerlegung & Muster
Schichtenmuster:
UILayer (Streamlit): Aufnahme/Upload, Ergebnisanzeige, Heatmaps, Optin/out.
LogicLayer: Preprocessing, InferenzOrchestrierung, FeedbackHandling, Metriken.
ServiceLayer: FLClient (Train/Send/Receive), ModelIO (ONNX), Explainability, optional Tipps/CO₂ServiceAdapter.
DataLayer: Lokaler Cache (Modelle, Metriken, Settings), optional Telemetrie ohne PII.
FLServerSide (Aggregator): Aggregation (FedAvg), Metriksammlung, ModelRegistryWrite.
Warum: Trennung steigert Änderbarkeit/Erweiterbarkeit (Q5), Skalierung (Q6) und Robustheit (Q7).
## 7.4 FederatedLearningDesign (EndtoEnd)
ClientLoop (Edge)
Nutzer:in macht Foto → lokale Inferenz (ONNX).
Optional Feedback („stimmt / stimmt nicht“) → lokales MiniFeintuning (wenige Schritte, vordef. LR/Epochen).
DeltaBerechnung (Gewichte/Gradienten, ggf. LoRAAdapter) → Senden an Aggregator (TLS).
Globales Modell bei nächster Runde ziehen und atomar ersetzen (Rollbackfähig).
ServerLoop (Aggregator)
Rundenstart → ClientSampling (z. B. 10–20 %).
FedAvg über eingehende Deltas; optional Gradient Clipping + DPRauschen σ (Q2).
Neue Modelversion v+1 in Registry speichern; Metriken (Accuracy/ValLoss) publizieren.
Sicherheits-/Datenschutzmaßnahmen
TLS erzwungen; keine Rohbilder; nur Deltas/Metriken (Q2).
Optional Secure Aggregation (Summe ohne EinzelEinblick).
Optin/out steuerbar in UI; Widerruf = sofortiger Stopp von Updates (Q2).
Warum: Erfüllt explizit Datenschutz/Usability/PerformanceZiele (Q1–Q4).
## 7.5 Daten & Modellstrategie
Daten: Nur temporäre EdgeZwischenschritte (Tensoren), keine PIIPersistenz.
Formate: Bilder lokal JPEG/PNG; Modelle ONNX (Edge), PT oder ONNX (Server).
Klassen: MVPSubset (z. B. Tomate, Banane, Apfel; frisch/grenzwertig/verdorben).
Evaluation: Getrennte Val/TestSplits für HackathonDatensatz; Reporting in UI (Q3).
Versionierung: model_v{round}.onnx + metrics_v{round}.json.
## 7.6 Sicherheits & Datenschutzstrategie
Keine Rohbilder außerhalb des Geräts (Q2).
Minimierung: Nur nötigste Telemetrie (aggregiert, PIIfrei).
KanalSicherheit: TLS überall, APIToken für Aggregator.
Rechtliches: KurzDatenschutzhinweis in der UI; Einwilligung für FL; Widerruf jederzeit (Q2).
Protokollierung: EdgeLogs lokal; ServerLogs ohne PII.
## 7.7 Performanz & Ressourcenstrategie
Ziele: Inferenz ≤ 3 s (95Perzentil), Modell ≤ 100 MB, Aggregation ≤ 10 s (HackathonScale) (Q4).
Mittel:
ONNXRuntime, INT8Quantisierung, ggf. Pruning.
Resize/CenterCropPreprocessing (224–256 px).
Heatmap asynchron oder ondemand.
FLRunden mit kleiner Batchzahl/Steps (Edgefreundlich).
Monitoring (Demo): Latenz, Accuracy, RundenDauer live im UI.
## 7.8 Skalierungs & Betriebsstrategie
Lokal (Hackathon): docker compose mit client*n, aggregator, registry (Dateisystem oder MinIO).
Cloudready: Trennung nach Services; horizontale Skalierung des Aggregators; Artefakte in S3/MinIO (Q6).
Rolling Models: Clients prüfen periodisch latest_version; atomarer Swap; Rollback per v-1.
## 7.9 Erweiterbarkeitsstrategie
Neue Lebensmittelklassen: Klassenliste/Labels in config.py; ReTrain + neue Version ausrollen (Q5).
Neues Modell: Austausch via ModelAdapter (einheitliche InferAPI); ONNX bevorzugt (Q5).
Anderes FLFramework: AdapterInterface FLClient, FLServer (Flower ↔ TFF) (Q5).
Optionale Services (Tipps/CO₂): per ProviderInterface; lokale Tabellen oder externe API (Q6).
## 7.10 Organisatorische Entscheidungen (Process & QoS)
Entwicklung: Trunkbased + feature branches; PRPflicht, 2AugenReview.
CI/CD (GitHub Actions): Lint (ruff/black), Typing (mypy), UnitTests (pytest), Build von DockerImages, ONNXSmokeTest.
Definition of Done: Tests grün, README aktualisiert, Metriken für letzte Runde dokumentiert, DemoSkript aktualisiert.
DokuArtefakte: /docs/architecture.md (dieses Arc42Doc), /docs/mvp_demo.md, DevpostTexte, PitchSkript.
Security Hygiene: .gitignore, keine Secrets im Repo; BeispielENV (.env.example).
Release: Tag pro DemoStand (v0.1hackathon), Assets (Video/Slides) im Release.
## 7.11 Alternativen & Tradeoffs (Kurz)
TFLite statt ONNX: Besser für Android/iOSEdge; Wechsel später möglich → ONNX heute schneller für DesktopWebDemo.
ReactFrontend: Höhere UXQualität; Aufwand > Nutzen im Hackathon.
MLflow Registry: Komfortabel; Overhead für MVP zu hoch.
Secure Aggregation jetzt: Erhöht Komplexität/Latenz; im MVP optional.
## 7.12 Mapping Entscheidungen ↔ Qualitätsziele

# Bausteinsicht
## Übersichtsdiagramm (textuell)
css
KopierenBearbeiten
[FreshLens Client (App)]
├─ UI Layer
│   ├─ Capture/Upload UI
│   ├─ Result & Heatmap View
│   ├─ Feedback & Consent UI
│   └─ Settings (FL Opt-in/out)
├─ Logic Layer
│   ├─ Inference Orchestrator
│   ├─ Pre-/Postprocessing
│   ├─ Feedback Handler
│   ├─ Metrics Collector
│   └─ Explainability Controller
├─ Service Layer
│   ├─ Model Runtime Adapter (ONNXRuntime)
│   ├─ FL Client Adapter (Flower)
│   ├─ Model I/O & Registry Client
│   ├─ Optional Tips/CO₂ Provider Adapter
│   └─ Telemetry (PII-free, optional)
└─ Data Layer
├─ Local Model Cache
├─ Local Settings Store
└─ Temp Tensor/Artifact Store (no raw image upload)

[FL Aggregator (Server)]
├─ Client Sampling
├─ FedAvg Aggregator (+ optional DP/Clipping)
├─ Metrics & Rounds
└─ Versioning → [Model/Schema Registry]

[Model/Schema Registry]
├─ Model Artifacts (e.g., ONNX/PT)
└─ Metadata (version.json, metrics.json)

(Optionale Nachbarsysteme)
[Tips/Recipes Service]   [CO₂ Estimator]
Begründung der Zerlegung.
Die Schichtenaufteilung (UI/Logic/Service/Data) isoliert UX, Orchestrierung, Integrationsadapter und Persistenz klar voneinander. Dadurch bleiben EdgeInferenz (ONNX, quantisiert) und Federated Learning (Flower/FedAvg) austauschbar/erweiterbar und erfüllen die Qualitätsziele Performanz, Datenschutz und Erweiterbarkeit. Der FLAggregator und die Registry sind bewusst eigenständige Bausteine, um Rundensteuerung, Modellversionierung und spätere CloudSkalierung zu entkoppeln.
### Enthaltene Bausteine (Blackboxen)
### Wichtige Schnittstellen
IInferService (Logic → Service):
predict(image: np.ndarray) -> {label: str, confidence: float, heatmap?: np.ndarray} — nutzt ONNX Runtime, erfüllt ≤3 s LatenzZiel.
IExplainabilityService (Logic → Service):
grad_cam(tensor: torch.Tensor, label: str) -> np.ndarray — optional zuschaltbar, da rechenintensiv.
IFLClient (Logic → Service):
train_local(feedback_batch) -> Delta / send_update(delta, round_id) / pull_global(round_id) -> ModelRef — TLSgesichert, keine Rohbilder.
IModelRegistry (Service ↔ Registry):
get_latest() -> (artifact_uri, meta) / put(version, artifact, metrics) — Datei/S3kompatibel.
ITipsProvider / ICO2Provider (optional):
get_tips(class, state) / estimate_co2(class, qty) — im MVP lokal oder via REST.

## Ebene 2 – Whitebox ausgewählter Bausteine
### Whitebox: UI Layer
Zweck/Verantwortung
Sichtbare Interaktion: Foto aufnehmen/hochladen, Ergebnis/Heatmap anzeigen, Feedback & Consent einholen, Settings/Optin/out.
Innere Struktur
Capture/Upload View → Validierung (Dateityp/Dimension), Übergabe an Logic.
Result View → Label (grün/gelb/rot), Confidence, optional HeatmapOverlay.
Feedback Widget → „stimmt / stimmt nicht“ (+ optional Klasse korrigieren).
Consent & Settings → DatenschutzKurzinfo, FL Optin/out, OfflineHinweise.
Demo Dashboard → einfache MetrikKacheln (Latenz, letzte FLRunde).
Schnittstellen
Events an Logic: onPhoto(image), onFeedback(label_ok, corrected_label?), onConsent(opt_in).
Besonderheiten/Qualität
Responsiv (Mobile/Desktop), klare Farbsemantik, ≤3 s bis Ergebnisanzeige Ziel.

### Whitebox: Logic Layer
Zweck/Verantwortung
Zentrale Orchestrierung von Bildfluss, Inferenz, Explainability, Feedback, FLZyklen, Metriken.
Innere Struktur
Preprocessing: Resize/CenterCrop, Normalisierung.
Inference Orchestrator: ruft IInferService auf; Timeout und FallbackHandling.
Postprocessing: Thresholding/LabelMapping, ConfidenceBerechnung.
Explainability Controller: optional GradCAM.
Feedback Handler: puffert bestätigte/korrigierte Labels → Local FineTune (kleine Schritte).
FL Controller: erstellt Deltas (LoRA/Weights/Gradients), sendet per IFLClient, zieht globale Versionen.
Metrics Collector: Latenz/Accuracy (lokal), Anzeige für Demo.
Schnittstellen
Ruft Services: infer, grad_cam, train_local, send_update, pull_global, get_latest.
Qualität
Asynchrone Pfade (Explainability, FL) blockieren nicht die KernUX „Foto→Antwort“.
### Whitebox: Service Layer
Zweck/Verantwortung
Technische Adapter kapseln Frameworks/Protokolle.
Bausteine
Model Runtime Adapter: ONNXRuntime/CPU bevorzugt; INT8Quantisierung.
FL Client Adapter (Flower): Teilnahmelogik, RundenHandshake, TLS; nur Deltas/Metriken.
Model I/O Client: Download/Cache neuer Versionen; Integrität (Hash).
Explainability Adapter: GradCAM Funktionen.
Tips/CO₂ Provider: optional REST/Lokaltabellen.
Qualität
Austauschbarkeit via Interfaces (TFF statt Flower, anderes Modellformat) ist vorgesehen.
### Whitebox: Data Layer (Client)
Zweck/Verantwortung
Lokale, PIIfreie Speicherung.
Bausteine
Model Cache (~/.freshlens/models/… oder AppCache)
Settings Store (Consent, Optin/out)
Temp Store (Tensors/Heatmaps) – flüchtig; kein RohbildUpload!
Qualität
Offlinefirst (Inferenz ohne Netz), robuste Fallbacks.
### Whitebox: FL Aggregator (Server)
Zweck/Verantwortung
Sichere Aggregation (FedAvg), Versionierung, MetrikPublikation.
Innere Struktur
Client Manager: Join/Leave, RoundSampling.
Aggregator: FedAvg; optional Gradient Clipping & Differential Privacy Noise.
Metrics: Acc/ValLoss je Runde, Teilnehmerzahl.
Publisher: schreibt model_v{round}.onnx + metrics_v{round}.json zur Registry.
Schnittstellen
POST /fl/update (binär Delta + JSONMetriken), GET /fl/model/latest, GET /fl/rounds.
Qualität
TLS zwingend; keine Rohdatenannahme.
### Whitebox: Model/Schema Registry
Zweck/Verantwortung
Zentrale Artefakt und Metadatenablage (Dateisystem oder S3/MinIO).
Innere Struktur
Artifact Store: Binärdateien (ONNX/PT).
Metadata Store: JSON (Version, Zeitstempel, EvalMetriken).
Retention/GC (später): Aufbewahrung/Pruning alter Versionen.
Schnittstellen
GET /models/latest → artifact_uri, meta
PUT /models/{version} → Upload + metrics.json
## Ebene 3 – Vertiefungen
### Whitebox: Inference Orchestrator (Logic)
Steps: Validate → Preprocess → Infer (ONNXRuntime) → Postprocess → Emit Result → (optional) Explainability → (optional) Record Metrics.
Fehlerfälle: Unlesbares Bild → klare UIFehlermeldung; Timeout → erneuter Versuch; nie AppAbsturz.
### Whitebox: FedAvg Aggregator (Server)
RoundStart(N): sample K Clients → collect deltas → Aggregate (∑ wᵢ Δᵢ / ∑ wᵢ) → Version++ → Publish → Report (global metrics).
Security: TLS, optionale Secure Aggregation in Zukunft.
## SchnittstellenDetails (Auszug)
Client ↔ Aggregator (HTTPS/gRPC)
Payloads: binär (Weights/Gradients/LoRA), JSON (Metriken, RoundInfo). Antworten: globales Modell (Artefakt) + Rundenmetadaten. Kein Bildtransfer.
Aggregator ↔ Registry (FS/S3/HTTPS)
Artefakte (.onnx/.pt), metrics_v{round}.json, version.json.
Client intern (InProcess)
Tensor/NDArray zwischen Preprocess/Infer/Postprocess/Explainability; UI erhält PNG/Canvas für Heatmap.
## Abhängigkeiten (kurz)
UI → Logic (Events/DTOs).
Logic → Services (Interfaces).
Services → Frameworks (ONNXRuntime, Flower).
FL Aggregator → Registry (persistente Artefakte).
Client ↔ Aggregator → Netzwerk (TLS).
## Qualitäts- & Architekturbezug
Performanz: ONNXRuntime + INT8Quantisierung; Explainability async/optional. Ziel: Inferenz ≤ 3 s.
Datenschutz: Bilder verbleiben lokal; nur ModellDeltas/Metriken übertragen; Optin/out im UI.
Erweiterbarkeit: Adapter für FLFramework/Modelle; Registrybasiertes Versioning.
Zuverlässigkeit: OfflineFirst; klare Fehlermeldungen bei schlechten Bildern; Retries für FLUpdates.
Skalierbarkeit: Aggregator/Registry als getrennte Deployments; Containerready; S3/MinIOAblage.
# Laufzeitsicht
Die Laufzeitsicht beschreibt, wie die FreshLens-Bausteine während der Ausführung interagieren.
Die Szenarien sind so gewählt, dass sie zentrale Architekturentscheidungen verdeutlichen (Privacy-by-Design, Federated Learning, Offline-First, asynchrone Erklärbarkeit).

## 8.1 Szenario 1 – Standardablauf: Foto aufnehmen und klassifizieren
Mermaid-Diagram:
sequenceDiagram
autonumber
actor User as Endnutzer:in
participant UI as UI Layer
participant Logic as Logic Layer
participant Pre as Preprocessing
participant Infer as Inference Service (ONNXRuntime)
participant UI2 as UI Layer (Result/Heatmap)

User->>UI: Foto aufnehmen/hochladen
UI->>Logic: onPhoto(image)
Logic->>Pre: Resize/Normalize → tensor
Pre-->>Logic: tensor
Logic->>Infer: predict(tensor)
Infer-->>Logic: label, confidence
Logic-->>UI: Ergebnis (label, confidence)
UI->>UI2: Anzeige (grün/gelb/rot)
alt Heatmap aktiviert (optional, async)
UI2->>Logic: requestHeatmap()
Logic->>Infer: grad-cam(tensor, label)
Infer-->>Logic: heatmap
Logic-->>UI2: heatmap
UI2->>UI2: Overlay Heatmap
end
Beschreibung:
Endnutzer:in macht ein Foto eines Lebensmittels, FreshLens klassifiziert es lokal und zeigt Ergebnis inkl. Confidence an.
Ablauf (Sequenzdiagramm – textuell):
User → UI Layer: "Foto aufnehmen/hochladen"
UI Layer → Logic Layer: onPhoto(image)
Logic Layer → Preprocessing: Resize, Normalisierung → Tensor
Logic Layer → Inference Service (ONNXRuntime): predict(tensor)
ONNXRuntime: Lokale Inferenz (CPU oder GPU) → Label, Confidence
Logic Layer: Postprocessing (Mapping Label → „frisch/…“)
Logic Layer → UI Layer: Ergebnisdaten (Label, Confidence)
UI Layer: Darstellung mit Farbcodierung (grün/gelb/rot)
(optional) UI Layer → Explainability Service: Heatmap generieren (asynchron)
UI Layer: Overlay Heatmap, wenn fertig.
Architektur-Besonderheiten:
Keine Netzverbindung notwendig.
Erfüllt QZ Benutzerfreundlichkeit, Performanz, Datenschutz.
Heatmap asynchron, um ≤ 3 s Zielzeit einzuhalten.

## 8.2 Szenario 2 – Feedback und lokales Feintuning
Mermaid-Diagram:
sequenceDiagram
autonumber
actor User as Endnutzer:in
participant UI as UI Layer
participant Logic as Logic Layer
participant FT as Local Trainer
participant Cache as Model Cache

User->>UI: "stimmt nicht" (+ korrektes Label)
UI->>Logic: onFeedback(false, corrected_label)
Logic->>FT: add_to_feedback_buffer(sample)
Note right of FT: Mini-Feintuning mit kleinem Batch/Epochen
FT->>Cache: load(model_vX)
FT->>FT: train(few_steps)
FT-->>Cache: save(model_vX_local)
Logic-->>UI: Bestätigung (lokale Verbesserung aktiv)
Beschreibung:
User korrigiert eine falsche Klassifikation, Client nutzt Feedback für kurzes lokales Fine-Tuning.
Ablauf:
User → UI Layer: Klick auf „stimmt nicht“ + Auswahl korrektes Label.
UI Layer → Logic Layer: onFeedback(false, corrected_label)
Logic Layer: Ergänzt korrigiertes Sample in Feedback Buffer.
Logic Layer → Local Trainer:
Lädt letztes Modell aus Model Cache
Fine-Tune für wenige Epochen mit Feedback Batch
Local Trainer: Updated Modellgewichte im Cache.
(optional) Logic Layer markiert Modell für nächstes FL-Update.
Architektur-Besonderheiten:
Training ist ressourcenlimitiert (z. B. wenige Batches) → auch auf schwachen Geräten möglich.
Feedback wird nur lokal gespeichert, kein Rohbild verlässt das Gerät.
Erhöht Erkennungsgenauigkeit langfristig über FL.

## 8.3 Szenario 3 – Federated Learning Runde (Online)
Mermaid-Diagram:
sequenceDiagram
autonumber
participant Agg as FL Aggregator
participant Client as FreshLens Client (Logic)
participant FL as FL Client Adapter
participant FT as Local Trainer
participant Reg as Model/Schema Registry

Agg->>Client: RoundInfo (sampling, round_id)
Client->>FL: join_round(round_id)
Client->>FT: train_local(feedback_batch)
FT-->>Client: local_model
Client->>FL: calc_delta(local_model, base_model)
FL->>Agg: send_update(delta, metrics)  (TLS)
Agg->>Agg: FedAvg(∑wᵢΔᵢ)/∑wᵢ
Agg->>Reg: put(model_v{round+1}, metrics)
Client->>Reg: get_latest()
Reg-->>Client: model_v{round+1}
Client->>FL: swap_model_atomically()
FL-->>Client: ack
Beschreibung:
Client nimmt an einer FL-Runde teil, sendet Modell-Deltas an Aggregator, empfängt neues globales Modell.
Ablauf:
FL Aggregator: Startet Runde → sendet RoundInfo an Clients (per Sampling).
Client (Logic Layer):
Prüft Opt-in/Netzverbindung
Lädt lokales Modell + Feedback-Daten
Führt kurzes lokales Training durch
Client (FL Service): Berechnet Deltas (Gewichte/Gradienten)
Client → Aggregator: Sendet Deltas + Trainingsmetriken (TLS, JSON/Binär)
Aggregator: Führt FedAvg Aggregation durch.
Aggregator → Registry: Speichert neue Modellversion + globale Metriken.
Client → Registry (oder Aggregator): Holt neues Modell, ersetzt lokal.
Architektur-Besonderheiten:
Datenschutz: nur Deltas, keine Rohbilder.
Fehlertolerant: Bei Verbindungsabbruch → lokales Modell bleibt aktiv.
Runde ≤ 10 s im Hackathon-Setup (simulierte Clients).

## 8.4 Szenario 4 – Offline-Nutzung mit späterer Synchronisation
Mermaid-Diagram:
sequenceDiagram
autonumber
actor User as Endnutzer:in
participant UI as UI Layer
participant Logic as Logic Layer
participant Infer as Inference (lokal)
participant FL as FL Client Adapter
participant Agg as FL Aggregator

User->>UI: Foto aufnehmen/klassifizieren
UI->>Logic: onPhoto(image)
Logic->>Infer: predict(tensor)
Infer-->>Logic: label, confidence
Logic-->>UI: Ergebnis anzeigen (offline möglich)

par später: Netzwerk wird verfügbar
Logic->>FL: ready_for_round()
FL->>Agg: join_when_invited()  (TLS)
Agg-->>FL: RoundInfo
FL->>Logic: trigger_local_train()
and
Logic->>FL: send_update(delta, metrics)
FL->>Agg: update()  (TLS)
end
Beschreibung:
User klassifiziert Lebensmittel offline; sobald Netz zurück ist, werden Feedback-Daten im FL genutzt.
Ablauf:
User macht Fotos → Klassifikation wie in Szenario 1.
Feedback wird lokal gespeichert.
Netzwerk reconnect erkannt → FL Controller triggert Teilnahme an nächster Aggregationsrunde.
Ablauf wie Szenario 3 (Schritte 2–7).
Architektur-Besonderheiten:
Erfüllt Offline-First.
Geringe Netzlast, da nur Modell-Deltas gesendet werden.

## 8.5 Szenario 5 – Fehlerfall: Ungültiges oder unbrauchbares Bild
Mermaid-Diagram:
sequenceDiagram
autonumber
actor User as Endnutzer:in
participant UI as UI Layer
participant Logic as Logic Layer
participant Pre as Preprocessing
participant Infer as Inference

User->>UI: Bild hochladen (unscharf / kein Lebensmittel)
UI->>Logic: onPhoto(image)
Logic->>Pre: preprocess(image)
Pre-->>Logic: tensor or error(no_food_detected)
alt Fehler im Preprocessing
Logic-->>UI: Fehlermeldung "Kein Lebensmittel erkennbar"
else Pre ok, Fehler in Inferenz
Logic->>Infer: predict(tensor)
Infer-->>Logic: error(low_confidence/invalid_input)
Logic-->>UI: Fehlermeldung + Hinweis erneut fotografieren
end
Beschreibung:
System erkennt, dass kein Lebensmittel erkennbar ist.
Ablauf:
User lädt unscharfes/leeres Bild hoch.
Preprocessing oder Inference Service wirft Fehlercode „no_food_detected“.
Logic Layer → UI Layer: Klare Fehlermeldung, Hinweis auf erneute Aufnahme.
Keine Speicherung, kein FL-Trainingstrigger.
Architektur-Besonderheiten:
Stabilität: Keine Abstürze bei fehlerhaften Eingaben.
UX: Sofortige Rückmeldung, ohne Nutzer warten zu lassen.

## 8.6 Szenario 6 – Demo-Modus für Hackathon
Mermaid-Diagram:
sequenceDiagram
autonumber
participant Demo as Demo Controller
participant C1 as Client #1
participant C2 as Client #2
participant Cn as Client #N
participant Agg as FL Aggregator
participant Reg as Model Registry
participant UI as Demo Dashboard

Demo->>C1: start_sim()
Demo->>C2: start_sim()
Demo->>Cn: start_sim()

par parallele Runden
C1->>Agg: send_update(delta1, metrics1)  (TLS)
C2->>Agg: send_update(delta2, metrics2)  (TLS)
Cn->>Agg: send_update(deltaN, metricsN)  (TLS)
end

Agg->>Agg: FedAvg + metrics_aggregate
Agg->>Reg: put(model_v{r+1}, metrics_global)
UI->>Reg: poll_metrics()
Reg-->>UI: metrics_global, runden_id
UI->>UI: Render: Accuracy-Chart, Rundenfortschritt, Beispiel-Heatmaps
Beschreibung:
Mehrere simulierte Clients nehmen an FL teil; UI zeigt Live-Metriken und Heatmaps.
Ablauf:
Demo Controller startet N Client-Instanzen (lokal/Docker).
Jede Instanz führt zufällig gewählte Klassifikationen + Feedback durch.
FL-Runden wie Szenario 3, mit Aggregation im Sekundenbereich.
UI (Demo Dashboard) zeigt: Accuracy Verlauf, Rundenanzahl, Beispiel-Heatmaps.
Architektur-Besonderheiten:
Ermöglicht Storytelling für Jury: „Viele Nutzer trainieren gemeinsam – ohne ihre Daten preiszugeben“.
Minimaler Netzwerk-Overhead, schnelle visuelle Effekte.
# Verteilungssicht
## 9.1 Ziel & Zweck
Die Verteilungssicht beschreibt, wie die Softwarebausteine von FreshLens auf die physische bzw. virtuelle Infrastruktur verteilt werden. Sie zeigt, welche Knoten (Geräte, Server, Container) existieren, welche Bausteine dort laufen, und über welche Kanäle sie kommunizieren.
Für den Hackathon ist eine lokale Simulation mit optionaler Cloud-Bereitstellung vorgesehen. Die Architektur ist so angelegt, dass sie später auf tausende Clients skalierbar ist.

## 9.2 Deployment-Übersicht
### 9.2.1 Hauptkomponenten & Knoten

## 9.3 Verteilung im Hackathon (lokal)
Textuelles Deploymentdiagramm (Mermaid):
mermaid
KopierenBearbeiten
graph TD
subgraph Client-Gerät
UI[UI Layer] --> Logic[Logic Layer]
Logic --> Service[Service Layer]
Service --> Data[Data Layer]
end

subgraph Lokale Docker-Umgebung
Agg[FL Aggregator]
Reg[Model/Schema Registry]
Opt[Optionale Services (Mock)]
end

Client-Gerät <--> Agg
Agg <--> Reg
Client-Gerät <--> Opt
Beschreibung:
Mehrere simulierte Clients können auf einem PC laufen (Docker oder native Prozesse).
Aggregator & Registry laufen ebenfalls lokal (Docker-Container).
Optionale Services können als lokale Python-Skripte oder Tabellen in der App integriert werden.
Kommunikation zwischen Client und Aggregator erfolgt über localhost (HTTPS oder HTTP für Demo).
## 9.4 Verteilung in einer skalierbaren Cloud-Variante
Textuelles Deploymentdiagramm (Mermaid):
mermaid
KopierenBearbeiten
graph TD
subgraph Edge-Clients
C1[Client 1 - Mobile]
C2[Client 2 - Desktop]
Cn[Client n - IoT/Tablet]
end

subgraph Cloud/Kubernetes
Agg[FL Aggregator Deployment]
Reg[Model/Schema Registry - S3/MinIO]
Tips[Tips/Recipes Service]
CO2[CO₂ Estimator Service]
end

C1 <--> Agg
C2 <--> Agg
Cn <--> Agg
Agg <--> Reg
C1 <--> Tips
C1 <--> CO2
Beschreibung:
Clients: laufen auf Benutzergeräten (Mobile App, PWA, Desktop-App).
Aggregator: als skalierbare Deployment-Instanz (Kubernetes, Autoscaling).
Registry: S3/MinIO-Storage, ggf. CDN für schnellen Modell-Download.
Optionale Services: können in eigenen Pods laufen oder als externe APIs angebunden werden.
Security: Alle Verbindungen TLS-verschlüsselt, API-Gateway für zentrale Authentifizierung.

## 9.5 Kommunikationskanäle & Protokolle

## 9.6 Deployment-Artefakte (MVP)
Docker-Compose Profile:
client – FreshLens-App mit UI/Logic/Service/Data.
aggregator – FL Aggregator mit Flower.
registry – MinIO oder lokales Filesystem.
mock-services – Optional für Tipps/CO₂.
Build-Artefakte:
freshlens_client:latest (Docker-Image oder Python-Package).
fl_aggregator:latest (Docker-Image mit Flower-Server).
model_registry (Ordner oder MinIO-Bucket).

## 9.7 Besondere Anforderungen an die Verteilung
Offline-First: Client muss unabhängig vom Aggregator funktionieren.
Geringe Hardwareanforderungen: Aggregator kann auf Raspberry Pi oder schwachem VM-Host laufen (Hackathon-Demo).
Sichere Aggregation: Optional Secure Aggregation auf Aggregator-Knoten.
Einfache Migration: Lokale Docker-Umgebung → Cloud-Kubernetes ohne Codeänderung.
# Technische Sicht
## 10.1 Ziel & Scope
Die technische Sicht beschreibt die konkreten Technologien, Protokolle, Bibliotheken und Artefakte, mit denen die in der Baustein und Laufzeitsicht definierten Funktionen umgesetzt werden. Sie dient als Arbeitsgrundlage für Implementierung, Test und Betrieb (HackathonDemo lokal, später Cloud).

## 10.2 TechnologieStack (MVP, mit Minimalversionen)

## 10.3 Schichten & interne APIs (technische Abbildung)
UILayer (Streamlit) ruft LogicLayer über interne PythonFunktionen/Controller auf.
LogicLayer konsumiert ServiceLayerAdapter (ONNXRuntime, FLClient, ModelIO, Explainability, optionale Provider).
DataLayer: lokaler Cache (Modelle, Settings, temporäre Artefakte), keine PII.
### KernInterfaces (Python, sinngemäß)
python
KopierenBearbeiten
class IInferService:
def predict(self, image_np: "HWC uint8") -> dict:  # {label, confidence, heatmap?}
...

class IExplainabilityService:
def heatmap(self, image_np, target_label: str) -> "HWC float32":
...

class IFLClient:
def train_local(self, feedback_batch) -> "LocalModel":
...
def compute_delta(self, base_model, local_model) -> bytes:  # binär (weights/lora)
...
def send_update(self, round_id: int, delta: bytes, metrics: dict) -> None:
...
def pull_global(self) -> "ModelRef":
...

class IModelRegistry:
def get_latest(self) -> tuple[str, dict]:  # (artifact_uri, meta)
def put(self, version: str, artifact_path: str, metrics: dict) -> None:
...

## 10.4 Externe Schnittstellen
### 10.4.1 Client ↔ FLAggregator (REST/gRPC)
Transport: HTTPS, optional gRPC
Auth: statischer Token im MVP (Header: Authorization: Bearer <token>)
RESTEndpoints (OpenAPISkizze):
yaml
KopierenBearbeiten
openapi: 3.0.3
info: {title: FreshLens FL Aggregator API, version: 0.1}
paths:
/fl/round:
get:
summary: Round info & sampling
responses:
'200': {description: ok}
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
metrics: {type: string, description: "JSON"}
responses:
'204': {description: accepted}
/fl/model/latest:
get:
summary: Download latest global model
responses:
'200':
content:
application/octet-stream: {}
/fl/metrics:
get:
summary: Global metrics for dashboard
responses:
'200': {description: ok}
(Optional gRPC – ProtoSkizze)
proto
KopierenBearbeiten
service Federated {
rpc GetRoundInfo (RoundRequest) returns (RoundInfo);
rpc SendUpdate (UpdateRequest) returns (Ack);
rpc GetLatestModel (ModelRequest) returns (ModelBlob);
rpc GetMetrics (Empty) returns (Metrics);
}
### 10.4.2 Aggregator ↔ Model/SchemaRegistry
S3/MinIO API oder FilesystemWrites.
Artefakte: model_v{round}.onnx, metrics_v{round}.json, version.json
### 10.4.3 Optionale Provider (REST, lokal ersetzbar)
Tips/Recipes: GET /tips?class=tomato&state=borderline → JSONListe
CO₂Estimator: GET /co2?class=banana&qty=1 → {co2_kg: 0.3}
(MVP: Tabellen im Code statt externer Dienste)

## 10.5 Datenformate & Schemata
### 10.5.1 BildI/O
Input: JPEG/PNG 8bit, RGB; Preprocessing: Resize(256) → CenterCrop(224), Normalisierung (Mean/Std).
Heatmap: HWC float32 [0..1], UIOverlay in PNG/Canvas.
### 10.5.2 Modell
Edge: ONNX (Opset 17+), INT8 quantisiert, Zielgröße ≤ 100 MB.
Training/Server: PyTorch (.pt) oder ONNX; Export/Import konsistent.
### 10.5.3 FLDelta & Metriken
Delta (binär): vollständige Gewichte oder Adapter (LoRA) als gepacktes Archiv (.npz/FlatBuffers).
Metrics (JSON) – Beispiel:
json
KopierenBearbeiten
{
"round": 12,
"client_id": "abc123",
"num_samples": 64,
"train_loss": 0.42,
"val_acc": 0.81,
"latency_ms": 750
}
### 10.5.4 RegistryMetadaten
json
KopierenBearbeiten
{
"version": "v12",
"artifact": "s3://freshlens/models/model_v12.onnx",
"created_at": "2025-08-10T10:30:00Z",
"metrics": { "val_acc": 0.83, "val_loss": 0.37 },
"compat": { "onnx_opset": 17, "input_size": [224, 224, 3] }
}

## 10.6 Konfiguration, Secrets & Profile
Konfigurationsquellen: .env, Environment Variablen, config.py
Profile: dev (lokal), demo (Hackathon), cloud (Kubernetes)
SecretsHygiene:
Keine Secrets im Repo; .env.example bereitstellen; lokale .env gitignored.

## 10.7 Sicherheit (Security) & Datenschutz
Transportverschlüsselung: TLS für Client↔Aggregator & Aggregator↔Registry.
Auth: BearerTokens im MVP; später mTLS/OIDC möglich.
Datensparsamkeit: keine Rohbilder, keine PII; nur Deltas/Metriken.
Optionale DP/Clipping: Gradient Clipping + DPRauschen σ am Aggregator.
Consent/Optin/out: UIgesteuert; Widerruf stoppt Updates sofort.
Logs: ohne PII; EdgeLogs lokal, ServerLogs rotation.

## 10.8 Build, Packaging & Deployment
### 10.8.1 Python Packaging
Struktur: freshlens/ (client), fl_aggregator/ (server), registry/
pyproject.toml mit Abhängigkeiten; ReproBuild via uv oder pip-tools.
### 10.8.2 DockerImages (Beispiele)
freshlens_client:latest – UI + Logic + Services + ONNXRuntime
fl_aggregator:latest – FlowerServer + TLS + RegistryClient
minio:latest (optional) – Artefaktablage
### 10.8.3 Compose (MVP)
Services: client*n, aggregator, registry, mock-services
Volumes: ./models:/models, ~/.freshlens:/cache
### 10.8.4 Kubernetes (später)
Deployments: aggregator (HPA), registry (S3/MinIO), api-gateway
ConfigMaps/Secrets für Endpoints/TLS/Token
Ingress (TLS), optional Istio/Linkerd

## 10.9 Observability (Logs, Metriken)
Client: Latenz (Inferenz), HeatmapDauer, Fehlerraten (no_food_detected), FPS der Kamera (optional).
Aggregator: RoundDuration, Participants, Global val_acc/val_loss, UpdateThroughput.
Export: JSONMetriken für Dashboard (StreamlitKacheln), optional PrometheusEndpoints in Cloud.

## 10.10 PerformanceBuds & Tuning
EdgeInferenz ≤ 3 s (95. Perzentil) auf CPU:
ONNX Runtime, INT8Quantisierung, Resize(256)→224, Batch=1.
FLRunde ≤ 10 s (HackathonSimulation):
geringe Steps/Client, kleine Deltas (LoRA), Sampling 10–20 %.
Modellgröße ≤ 100 MB:
PostTrainingQuantization, optional Pruning.
Heatmap ondemand: async, kein Blocker für Ergebnisanzeige.

## 10.11 Teststrategie
UnitTests: Pre/Postprocessing, LabelMapping, RegistryI/O.
InferSmokeTest: ONNXModell laden + DummyBild → plausibles Label.
FLSimTest: 3–5 Clients, 2–3 Runden, Aggregation konsistent, Version++
PerfTests: Latenz & Throughput (lokal), Modellgröße Check.
SecurityChecks: TLSPflicht, Ablehnung ohne Token, kein BildEndpoint.

## 10.12 Kompatibilität & Portabilität
OS: Linux/Mac/Win (Client als Python/Streamlit), Mobile via PWA (später nativ).
CPUOnly kompatibel; GPU beschleunigt Heatmap/Training, aber optional.
ONNX für EdgePortabilität, Export aus PyTorch.

## 10.13 Migrations & UpdateStrategie
ModelVersioning: semver/roundbasiert (v{round}); latest_version in Registry.
Atomarer Swap auf Client: Download → Verify Hash → Replace → Rollback bei Fehler.
SchemaPatches (optional): neue Felder rückwärtskompatibel, Clients übernehmen bei Neustart.

## 10.14 BeispielFlows (technisch)
### 10.14.1 EdgeInferenz
UI → Logic.preprocess → ONNXRuntime.run → Logic.postprocess → UI.render
### 10.14.2 FLUpdate
LocalTrainer.train → FLClient.compute_delta → HTTPS POST /fl/update → FedAvg → Registry.put → Client.pull_global

## 10.15 Offene Punkte / Risiken (technisch)
Secure Aggregation aktuell optional (Komplexität vs. DemoNutzen).
ExplainabilityKosten auf schwacher Hardware → daher Toggle & async.
Datensatzqualität beeinflusst Genauigkeit; HackathonDatensatz begrenzt.
Mobile Verpackung (PWA/native) nach MVP einplanen.

# Querschnittliche Konzepte
## 11.1 Fachliches Modell (Domänenmodell, kompakt)
Kernobjekte:
FoodItem (Bild, optional KategorieHinweis)
Prediction (label ∈ {frisch, grenzwertig, verdorben}, confidence ∈ [0..1], timestamp)
Feedback (ok:boolean, corrected_label? )
EdgeModel (version, hash, onnx_caps, quantization)
FLDelta (binär serialisierte UpdateArtefakte + Metriken)
GlobalModel (version, metrics, artifact_uri)
Invarianten:
Rohbilder verlassen nie das Gerät.
Prediction ist nur für das lokal genutzte EdgeModel gültig.
Feedback wird nur lokal für FineTuning/FLDelta verwendet.
## 11.2 UX/Interaction (OneClick, Barrierefreiheit, Erklärbarkeit)
OneClickFlow: Foto → Ergebnis in ≤ 3 s → optional Heatmap.
Darstellung: Farbkodierung (grün/gelb/rot), Klartext, Confidence (z. B. „78 %“).
Erklärbarkeit (optional): GradCAMOverlay („Diese Bereiche waren entscheidend.“).
Barrierefreiheit: ausreichende Kontraste, TastaturNutzung, AltTexte für Heatmaps, skalierbare Schriftgrößen.
Fehlermeldungen: kurze, konkrete Hinweise („Kein Lebensmittel erkennbar. Bitte erneut fotografieren.“).
Datenschutzkommunikation (inApp): Kurztext + Optin/out für FL, jederzeit widerrufbar.
## 11.3 Security & Privacy (PrivacybyDesign)
Datenminimierung: kein Versand von Rohbildern/PII, nur Deltas/Metriken.
Transport: TLS erzwungen (Client↔Aggregator, Aggregator↔Registry).
Authentisierung/Autorisierung: MVP: BearerToken; später mTLS/OIDC.
Federated LearningHärtung: Gradient Clipping; optional Differential Privacy (σ, ClipNorm).
Logging: ohne PII; EdgeLogs lokal; ServerLogs rotiert.
Berechtigungen: Prinzip der geringsten Rechte (Aggregator ohne Zugriff auf Rohdaten; Registry ohne ClientSchlüssel).
Widerrufsrecht: Optout stoppt FLUpdates sofort; lokales Modell bleibt funktional.
## 11.4 Datenlebenszyklus (Edgezentrisch)
## 11.5 Fehlermanagement & Resilienz
Kategorien: Benutzerfehler (schlechtes Bild), technische Fehler (Timeout, Netzwerk), Modellfehler (niedrige Confidence).
Strategie:
Benutzerfehler → freundliche, konkrete Hilfen.
Netzwerkfehler → OfflineFallback; RetryBackoff für FL.
Modellfehler → „unsicher“ anzeigen + Tipp, neues Foto zu machen; Heatmap deaktivieren wenn zu teuer.
Grenzwerte: Max. Inferenzzeit (z. B. 3000 ms) → UI informiert, Ergebnis folgt ggf. „später“, Heatmap asynchron.
## 11.6 Observability (Metriken, Tracing, Health)
ClientMetriken: Latenz Inferenz, HeatmapZeit, Fehlerraten (no_food_detected), Modellversion.
AggregatorMetriken: RundenDauer, Anzahl Teilnehmer, globale Accuracy/ValLoss, UpdateThroughput.
HealthChecks: /healthz auf Aggregator (Ready/Liveness); RegistryReachability.
Dashboard (Demo): StreamlitKacheln für AccuracyVerlauf, RundenID, BeispielHeatmaps.
Datenschutz: Metriken strikt ohne PII, nur aggregiert.
## 11.7 Internationalisierung & Lokalisierung
TextKataloge: UIStrings zentral; Sprachen: DE (Default), EN (für Devpost).
Formate: Dezimalzeichen, Datums/Zeitformat lokalisiert.
Technik: einfache Schlüsselbasierte LookupFunktion; keine LaufzeitÜbersetzung externer Dienste.
## 11.8 Konfiguration & FeatureFlags
Quellen: .env + config.py + ENVVariablen.
Wichtige Flags:
HEATMAP_ENABLED (true/false)
QUANTIZE_INT8 (true/false)
FL_ENABLED (true/false)
OFFLINE_ONLY (true/false)
MODEL_SOURCE (registry|local)
Profiles: dev, demo (Hackathon), cloud.
SicherheitsKonfig: Zertifikate/Token nie ins Repo, *.example bereitstellen.
## 11.9 PerformanceKonzept
Zielwerte: Inferenz ≤ 3 s (95P), FLRunde ≤ 10 s (Demo), Modell ≤ 100 MB.
Maßnahmen:
ONNX Runtime + INT8Quantisierung; 224px Input; Batch=1.
Heatmap asynchron/ondemand.
FL mit kleinen lokalen Steps, LoRA/kompakte Deltas, ClientSampling.
Monitoring: perRequest Latenz, Perzentile, Warnschwellen in UI.
## 11.10 Caching & Versionierung
ClientCache: ModellArtefakt + Hash, atomarer Swap; Rollback auf v-1.
Registry: semver/roundbasiert (v{round}), latest_version als Zeiger.
HTTPCaching: ETag/IfNoneMatch bei ModellDownload (CloudVariante).
## 11.11 FederatedLearningKonzepte (Betriebsregeln)
Rundensteuerung: Aggregator startet Runden, sampled Clients (z. B. 10–20 %).
UpdateTypen: volle Gewichte oder Adapter (LoRA); Binärformat definiert.
Sicherheit: TLS Pflicht; optional Secure Aggregation (Summe ohne Einzeleinblick).
Qualität: Aggregator validiert global gegen ReferenzSplit; veröffentlicht Metriken.
Fairness: einfache Gewichtung nach Samples; perspektivisch RobustAggregation (TrimmedMean/Krum) möglich.
## 11.12 Explainability (XAI) – Leitlinien
Methode: GradCAM/GradCAM++ für Klassifikationslayer.
Nutzung: nur auf Nutzerwunsch oder bei „grenzwertig“ automatisch.
Darstellung: halbtransparente Heatmap; Legende („wärmer = relevanter“).
Performance: GPU nutzt, sonst CPU; kein Blocker für Ergebnisanzeige.
Grenzen (Hinweis): „Erklärung ist heuristisch, nicht beweisend.“
## 11.13 Zugriffsschicht & Adapter (Austauschbarkeit)
ServiceAdapter: IInferService, IExplainabilityService, IFLClient, IModelRegistry.
Ziel: Austausch von ONNXRuntime/TFLite, Flower/TFF, MinIO/FS ohne UI/LogicÄnderung.
VersionKompatibilität: Adapter prüfen ModellMetadaten (opset, inputshape).
## 11.14 APIVersionierung & Kompatibilität
AggregatorAPI: /v1/* Endpunkte; breaking changes → /v2/*.
Rückwärtskompatible Felder: neue optionale JSONKeys tolerieren; strikte SchemaValidierung serverseitig.
## 11.15 Test und Qualitätssicherung (crosscutting)
KontraktTests: Client↔Aggregator (DeltaUpload, ModellFetch).
SmokeTests: ONNXLaden + DummyInference.
XAITests: HeatmapKonsistenz (Formate, Overlays).
FLSimTests: mehrere Clients, 2–3 Runden, deterministische Aggregation.
SecurityTests: TLS erzwungen, 401/403 ohne Token, keine UploadRohbilder.
Leistungstests: LatenzBudget, Modellgröße, RoundDuration.
CIChecks: Lint/Type/Unit, ContainerBuild, ArtefaktHashVerify.
## 11.16 Accessibility (A11y) – MinimalStandard
Kontraste & Farben: WCAG AA; Rot/Grün zusätzlich mit Symbol/Text.
Tastaturbedienung: alle Aktionen erreichbar; FokusRinge sichtbar.
Screenreader: ARIALabels für Ergebnis/Confidence/Heatmap.
Animationen: reduzierbar (MotionSickness vermeiden).
## 11.17 Compliance & Ethik
DSGVOKonformität: Optin/out; Datensparsamkeit; transparente Hinweise.
BiasRisiko: Trainingsdaten dokumentieren; Fehlklassifikationen sichtbar machen; Feedback erleichtern.
Rechtliche Hinweise: „Kein medizinischer/chemischer Test; nur visuelle Einschätzung.“
## 11.18 DevEx & Betriebsregeln
RepoStruktur: freshlens_client/, fl_aggregator/, registry/, docs/.
ADROrdner: wichtige Architekturentscheidungen knapp dokumentieren.
Runbooks: Start/Stop, Zertifikatswechsel, ModellRollback.
ReleaseProzess: Tagging pro DemoStand (Devpost), ReleaseNotes, ArtefaktHashes.
## 11.19 Fehlerbudget & SLOSkizzen (für später)
SLO Client: 95 % Inferenz ≤ 3 s; Fehlerquote (no_food_detected) ≤ 5 % je Datensatzqualität.
SLO Aggregator: 99 % erfolgreiche Rundenstarts; RoundDuration ≤ 10 s (Demo).
Fehlerbudget: dokumentiert, um Prioritäten (Features vs. Stabilität) zu steuern.

# Architekturentscheidungen

# Qualitätsanforderungen
## 11.1 Vollständige Liste (operationalisiert)
Hinweis: Prioritäten gemäß 🟢 hoch / 🟡 mittel / 🟠 niedrig.
Jede Anforderung hat eine klare Akzeptanzbasis (messbar/prüfbar).



## 11.2 Qualitätsbaum (Übersicht)
Qualität (FreshLens)
├─ Funktionale Eignung
│  ├─ Klassifikation (QF-01)
│  └─ Explainability optional (QF-02)
├─ Sicherheit & Datenschutz
│  ├─ Kein Rohbild-Transfer (QS-01)
│  ├─ TLS überall (QS-02)
│  └─ DSGVO/Opt-in/out (QS-03)
├─ Benutzbarkeit
│  ├─ One-Click UX (QU-01)
│  └─ Feedback/Korrektur (QU-02)
├─ Performance & Ressourcen
│  ├─ Inferenz ≤ 3 s p95 (QE-01)
│  ├─ FL-Runde ≤ 10 s (QE-02)
│  └─ Modell ≤ 100 MB (QE-03)
├─ Genauigkeit
│  ├─ Accuracy ≥ 80 % (QA-01)
│  └─ FL-Verbesserung (QA-02)
├─ Zuverlässigkeit & Robustheit
│  ├─ Offline-First (QR-01)
│  └─ Fehlerhandling (QR-02)
├─ Änderbarkeit & Erweiterbarkeit
│  ├─ Modell-/Runtime-Adapter (QM-01)
│  └─ FL-Framework-Adapter (QM-02)
├─ Skalierbarkeit & Portabilität
│  ├─ Getrennte Deployments (QSc-01)
│  └─ CPU-Only lauffähig (QP-01)
├─ Interoperabilität
│  └─ S3/MinIO Registry (QI-01)
├─ Erklärbarkeit
│  └─ Confidence/Heatmaps (QX-01)
├─ Nachhaltigkeit (produktbezogen)
│  └─ CO₂-Hinweis (QN-01)
└─ Observability & Testbarkeit
├─ Demo-Metriken (QO-01)
└─ CI-Tests (QT-01)
## 11.3 Qualitätsszenarien (Nutzungs & Änderungsszenarien)
Format: [ID] Titel – Kontext/Stimulus → Systemreaktion (mit Messgröße)
### 11.3.1 Nutzungsszenarien (Laufzeit)
US-01 Inferenz Standardfall
Kontext: Smartphone mit durchschnittlicher CPU, stabile Lichtverhältnisse.
Stimulus: Nutzer:in nimmt Foto auf.
Reaktion: Lokale Inferenz liefert Label + Confidence.
Messung: p95 ≤ 3 s (QE01), korrekter Rückgabewert (QF01).
US-02 OfflineFirst
Kontext: Kein Internet.
Stimulus: Nutzer:in nimmt Foto auf.
Reaktion: Klassifikation funktioniert; kein Netzwerkzugriff.
Messung: Inferenz erfolgreich, keine Netzfehler (QR01).
US-03 Explainability on Demand
Kontext: Ergebnis liegt vor; HeatmapToggle aktiviert.
Stimulus: Nutzer:in klickt „Erklären“.
Reaktion: GradCAM Overlay erscheint asynchron.
Messung: Heatmap gerendert; InferenzLatenz bleibt unverändert (QF02, QX01).
US-04 Fehlerhaftes Bild
Kontext: Unscharfes Bild, kein Lebensmittel erkennbar.
Stimulus: Upload.
Reaktion: Klare Fehlermeldung, kein Absturz.
Messung: UIHinweis „kein Lebensmittel erkennbar“, ErrorRate dokumentiert (QR02).
US-05 Feedback & Korrektur
Kontext: Ergebnis ist falsch.
Stimulus: „Stimmt nicht“ + korrektes Label.
Reaktion: Lokale Pufferung, optional MiniFeintuning.
Messung: Ereignis geloggt; lokales FineTuning ausführbar ≤ 2 s Setup (QU02).
US-06 Federated Round Online
Kontext: Optin aktiv, Netz vorhanden.
Stimulus: Aggregator startet Runde.
Reaktion: Client trainiert kurz, sendet Delta, erhält neues Modell.
Messung: Runde ≤ 10 s bei N≈5–10, TLS erzwungen (QE02, QS02).
US-07 Privacy Enforcement
Kontext: Normale Nutzung.
Stimulus: Klassifikation/FLTeilnahme.
Reaktion: Kein RohbildTraffic, nur Deltas/Metriken.
Messung: Netzwerktrace ohne BildPayload (QS01).
US-08 Genauigkeitsziel Demo
Kontext: HackathonValSet.
Stimulus: BatchInference.
Reaktion: Accuracy report.
Messung: Top1 ≥ 80 % (QA01).
US-09 ModellDownload & Swap
Kontext: Neue Version in Registry.
Stimulus: Client prüft „latest“.
Reaktion: Download, HashVerify, atomarer Swap.
Messung: Erfolgsquote ≥ 99 %, Rollback bei Fehler (QP01, QSc01).
US-10 DemoMetriken live
Kontext: HackathonDemo.
Stimulus: Mehrere Runden.
Reaktion: Dashboard zeigt Accuracy, Rundenzeit, Teilnehmer.
Messung: Kacheln aktualisieren ≤ 2 s nach Rundenende (QO01).
### 11.3.2 Änderungsszenarien (Evolvierbarkeit)
CS-01 Modellwechsel
Stimulus: Neues ONNXModell.
Änderung: Artefakt austauschen.
Erwartung: Kein UICodeChange, SmokeTest grün.
Messung: Austausch ≤ 1 h Aufwand, Tests bestehen (QM01).
CS-02 FLFrameworkTausch
Stimulus: Wechsel Flower → TFF.
Änderung: AdapterImplementierung.
Erwartung: Client/Server laufen weiter.
Messung: IntegrationsDemo ≤ 2 PT, vorhandene Tests grün (QM02).
CS-03 KlassenErweiterung
Stimulus: Neue Lebensmittelkategorie.
Änderung: LabelListe + Training aktualisieren.
Erwartung: UI unverändert; nur Config/Model.
Messung: Neue Klasse erscheint; Regressionstests grün (QM01).
CS-04 PerformanceTuning
Stimulus: p95 > 3 s auf schwacher CPU.
Änderung: stärkere Quantisierung/Pruning.
Erwartung: Latenz sinkt, Accuracy bleibt ≥ 80 %.
Messung: p95 ≤ 3 s, Accuracy ≥ Ziel (QE01, QA01).
CS-05 Secure Aggregation aktivieren
Stimulus: Höhere PrivacyAnforderung.
Änderung: SecureAgg in Aggregator.
Erwartung: Rundenzeit steigt nur moderat.
Messung: ΔRundenzeit ≤ +30 %, Funktionalität unverändert (QS01/02).
CS-06 CloudUmzug
Stimulus: Skalierung → Kubernetes.
Änderung: Manifeste, Ingress/TLS, S3Backend.
Erwartung: Funktion identisch; Latenz stabil.
Messung: SmokeTests grün; RoundTime ±10 % (QSc01).
CS-07 UIFrameworkTausch
Stimulus: Wechsel Streamlit → WebApp.
Änderung: UI neu, Logic/Services bleiben.
Erwartung: Schnitterhaltung der internen Interfaces.
Messung: APIVerträge unverändert; E2ETests grün (QU01, QM01).
CS-08 Logging/Observability ausbauen
Stimulus: Bedarf an tieferen Metriken.
Änderung: PrometheusExporter/Tracing.
Erwartung: Keine PII; geringe OverheadKosten.
Messung: CPUOverhead < 5 %, PIIScan ok (QO01, QS03).
## 11.4 Verifikation & Nachweisführung
Tests & Messungen:
InferenzLatenztest (p95), AccuracyEvaluation (HackathonValSet), RoundTimer.
Netzwerktraces (kein BildPayload).
TLSErzwingungstest (Handshake required).
SmokeTests für ModellSwap & Registry.
Artefakte:
metrics_v{round}.json, perf_report.md, privacy_audit.md.
Abnahme im Hackathon:
LiveDemo (US01/02/06/10), Report (QA01/QE01/QE02/QS01/02), CodeCI grün.

# Risiken und technische Schulden
## 12.1 Methodik & Legende
Wahrscheinlichkeit (P): niedrig / mittel / hoch
Schaden (S): niedrig / mittel / hoch
Risikostufe (R): Heuristik aus P×S → niedrig / mittel / hoch / kritisch
Status: offen / reduziert / akzeptiert / geschlossen
Zeithorizont: H Hackathonkritisch (jetzt), K Kurzfristig (≤ 4 Wochen), M Mittelfristig (≤ 3 Monate)
Anmerkungen zu Security/FLSonderrisiken
Poisoning (R07): Robustere Aggregation (Median/Krum) nach Hackathon denkbar.
Inversions/Leakage (R08): Differential Privacy + Clipping und Optin setzen starkes Signal.
Secure Aggregation: im MVP optional; kann R07/R08 weiter senken (PerformanceTradeoff).

## 12.3 Technische Schulden (Debt Register)
PT = Personentage (grobe Schätzung)


## 12.4 Maßnahmenplan (Risk Burndown)
### Sofort (Hackathonkritisch, H)
R01 Latenz: Quantisierung aktiv, Input 224px, Heatmap async (Gate in CI).
R02 Accuracy: TransferLearning finalisieren, ValSet messen, Confidence anzeigen.
R04 LiveDemo: BackupVideo produzieren, OfflineScript, 2. Gerät bereit.
R06 Datenschutz: Endpoints prüfen (kein BildUpload), TLS erzwingen, Logs ohne PII.
R14 TLS: Zertifikate/Ports testen, FallbackPlan.
R18 SafetyDisclaimer: Prominent im UI (insb. bei „grenzwertig“).
TD04/05/11/14/18/19: MinimalCI (Lint/Unit/InferSmoke), ModelGate, ThreatCheck, Disclaimer, QuantSkript.
### Kurzfristig (≤ 4 Wochen, K)
R07/08 FLRobustheit/Privacy: Clipping + DP standardisieren, einfache AusreißerChecks.
R09 ModellSwap: HashIndex + atomarer Replace + Rollback Test.
TD01 AuthHärtung: OIDC/mTLS Konzept, TokenRotation.
TD07 RegistryIndex/Backup: index.json, GCRoutine, nightly backup.
TD12/17 Error/OfflineUX: Einheitliche Fehlercodes, Banner, RetryPolicy.
TD08 A11yQuickcheck: Kontraste, AriaLabels.
### Mittelfristig (≤ 3 Monate, M)
R12 Bias: DatensatzErweiterung, aktive Lernstrategie.
TD02/06/13/16: Secure AggregationPilot, DVC/MLflow, robuste AusreißerErkennung, Prom/OTel.
TD10 MobilePackaging: PWA→Capacitor/Flutter Pfad.

## 12.5 RisikoIndikatoren & Monitoring
LatenzIndikatoren: p95 Inferenzzeit, CPULoad, HeapNutzung.
QualityIndikatoren: val_acc/val_loss pro Runde, ΔAccuracy.
SecurityIndikatoren: TLSHandshakeFehler, abgelehnte Requests, LogScanner (PIIFilter).
FLIntegritätsindikatoren: Verteilung der UpdateNormen, LossAusreißer pro Client.
DemoGesundheit: AggregatorRoundTimer, RegistryVersion, ClientAnzahl.

## 12.6 Abnahmekriterien (Hackathon)
Performance: p95 ≤ 3 s (Edge), FLRunde ≤ 10 s (Simulation).
Genauigkeit: Top1 Accuracy ≥ 80 % im HackathonValSet.
Privacy: Kein RohbildTraffic; TLS erzwungen; Optin/out vorhanden.
DemoRobustheit: BackupVideo, OfflineSkript, LiveDashboard (Accuracy/Runden).
Doku/Compliance: Disclaimer sichtbar, KurzDatenschutztext, Lizenzen/Assets sauber.
## Checkliste – Hackathon Generalprobe (FreshLens)
Ziel: Innerhalb von max. 30 Minuten vor dem Pitch muss klar sein, dass die Demo funktioniert, alle Kernaussagen sitzen und es keine bösen Überraschungen gibt.
## A. Technische Funktionsprüfung

## B. Story & Pitch

C. Backup-Plan

## D. Finales Paket für Devpost

# 14. Glossar – FreshLens
Einheitliche Definitionen der wichtigsten Begriffe und Abkürzungen im Projekt.

| Rolle | Kontakt | Erwartungshaltung |
| Endnutzer:innen (Privatpersonen) | Hackathon-Testpersonen, spätere App-Nutzer:innen | - Einfache, intuitive Bedienung („One-Click“)- Schnelle und verlässliche Frischeerkennung- Datenschutz: keine Weitergabe privater Bilder- Optionaler Mehrwert wie Tipps, Rezepte oder CO₂-Anzeige |
| Hackathon-Jury | Offizielle Jurymitglieder | - Klare Problemdefinition und Impact-Story- Sichtbare technische Innovation (Federated Learning im Einsatz)- Funktionierende End-to-End-Demo mit nachvollziehbarem Ablauf- Gute Präsentation und dokumentierte Architektur |
| Hackathon-Organisatoren | Devpost / KIRO-Team | - Vollständige und rechtzeitig eingereichte Submission- Technisch lauffähige Demo- Einhaltung der Hackathon-Regeln und -Kriterien |
| Entwicklungsteam | Projektteam FreshLens | - Klare Architektur mit modularen Schnittstellen- Saubere Trennung von UI, Logik, Services und Datenhaltung- Eindeutige Dokumentation für schnelle Weiterentwicklung- Schnelle Integration neuer Modelle oder Funktionen |
| Datenschutzbeauftragte | Im Hackathon: Entwicklungsteam selbst, später ggf. externe DSB | - DSGVO-konforme Verarbeitung- Keine Speicherung oder Weitergabe personenbezogener Daten- Nachvollziehbare Dokumentation der Datenschutzmaßnahmen |
| Partnerorganisationen (NGOs, Nachhaltigkeitsinitiativen) | Potenzielle Pilotpartner | - Niedrige Eintrittshürde für Beteiligung (kein technisches Setup notwendig)- Messbare Nachhaltigkeitseffekte- Positive Öffentlichkeitswirkung |
| Technologie-Partner | Anbieter von FL-Frameworks (z. B. Flower), Modell-Hosting, Cloud-Infrastruktur | - Klare API- und Integrationspunkte- Dokumentation der Systemarchitektur und -anforderungen- Potenzielle Referenzanwendung für deren Technologien |
| Marketing & Kommunikation | Teammitglieder oder externe PR | - Prägnante Botschaften und visuelle Materialien- Storytelling mit messbarem Impact (z. B. eingesparte Lebensmittel in kg) |
| Open-Source-Community | Entwickler:innen, die das Projekt forken oder erweitern wollen | - Vollständige, verständliche Entwicklerdokumentation- Klarer Beitragspfad (Contribution Guidelines)- Modul- und API-Übersicht |
| Investoren / Fördergeber | Potenzielle Unterstützer nach dem Hackathon | - Nachweisbarer Marktbedarf- Skalierbare technische Architektur- Roadmap für Weiterentwicklung und Monetarisierung |
| Regulierungsbehörden | Falls später im Handel oder in der Lebensmittelbranche eingesetzt | - Nachweis der Einhaltung gesetzlicher Standards- Transparenz in Bezug auf Datenquellen und Modellentscheidungen |

| Kategorie | Randbedingung | Erläuterung |
| Technisch | Nur Open-Source-Komponenten im MVP | Im Hackathon dürfen nur frei verfügbare Frameworks, Bibliotheken und Modelle eingesetzt werden, um Lizenzkonflikte zu vermeiden (z. B. Flower für FL, PyTorch/TensorFlow, Grad-CAM, Streamlit). |
|  | Laufzeitumgebung begrenzt | MVP muss auf handelsüblichen Laptops oder Standard-Smartphones lauffähig sein (kein High-End-Cluster nötig). |
|  | Modellgröße ≤ 100 MB | Um schnelle Downloads, geringe Speicherbelastung und mobile Nutzung zu gewährleisten. |
|  | Lokale Inferenz als Pflicht | Frischeerkennung muss auch offline (ohne Internet) funktionieren, damit FL-Ausfall nicht den Kernnutzen blockiert. |
|  | Federated Learning Simulation | Da im Hackathon nicht genug reale Endgeräte verfügbar sind, erfolgt FL-Demonstration über simulierte Clients auf einer oder wenigen Maschinen. |
|  | Kompatibilität mit Docker | Architektur muss containerisierbar sein, um nach dem Hackathon leicht auf Cloud- oder Testumgebungen deployt werden zu können. |
|  | Minimale Hardwareabhängigkeit | GPU-Nutzung optional; bei fehlender GPU muss ein CPU-Fallback nutzbar sein (auch wenn langsamer). |
|  | Modulare Architektur (UI / Logic / Service / Data) | Muss strikt eingehalten werden, um schnelle Anpassungen während des Hackathons zu ermöglichen. |
| Organisatorisch | Feste Hackathon-Deadline | Submission muss vor einer fixen Uhrzeit auf Devpost hochgeladen sein; alle Präsentationsmaterialien müssen zu diesem Zeitpunkt fertig sein. |
|  | Teamgröße begrenzt | Entwicklungsteam besteht aus wenigen Personen → Fokus auf MVP statt Vollversion. |
|  | Zeitbudget | Entwicklung + Test + Video-Produktion müssen in wenigen Tagen abgeschlossen sein. |
|  | Demo-Fokus | Präsentation muss live oder als Video zuverlässig funktionieren, auch wenn einzelne Features noch unvollständig sind. |
|  | Dokumentationspflicht | Für Jury und spätere Nutzung ist eine klare, knappe technische Dokumentation zu erstellen (Devpost + internes Repo). |
| Rechtlich / Politisch | DSGVO-Konformität | Keine Speicherung oder Verarbeitung personenbezogener Daten auf Servern; Rohbilder verbleiben immer lokal. |
|  | Transparente Datenschutzkommunikation | In der App muss klar ersichtlich sein, wie Daten verarbeitet werden, inkl. Opt-in/Opt-out für FL-Training. |
|  | Keine markenrechtlich geschützten Assets | Bilder, Icons, UI-Elemente müssen entweder selbst erstellt oder unter freier Lizenz nutzbar sein. |
|  | Ethische Standards für KI | Klassifikationsmodelle dürfen keine diskriminierenden Muster enthalten (z. B. bei Lebensmitteln aus verschiedenen Kulturen). |
|  | Open-Source-Lizenz | Der Hackathon-MVP wird unter einer offenen Lizenz veröffentlicht, um Forks und Weiterentwicklung zu ermöglichen (z. B. MIT oder Apache 2.0). |

| Kommunikationsbeziehung | Fachliche Eingaben an FreshLens | Fachliche Ausgaben von FreshLens |
| Endnutzer:in → FreshLens-App (Client) | Lebensmittel-Foto; optional Kategorie-Hinweis; Feedback/Korrektur („stimmt / stimmt nicht“); Opt-in/Opt-out Federated Learning; Zustimmung Datenschutz-Kurzinfo | Klassifikation (frisch / grenzwertig / verdorben); Confidence-Score; optional Heatmap; kurze Begründung/Erklärung; optional Tipps/Rezepte; optional CO₂-Schätzung |
| FreshLens-App → FL-Aggregator | Federated Updates (Modellgewichte/Gradienten, aggregierbare Trainingsmetriken – aber keine Bilder, keine Rohdaten); optional Schema-Kandidaten (nur Schlüssel/Typ-Zähler) | Aggregiertes globales Modell; Rundenzähler & globale Metriken; optionale Schema-Patches (neue optionale Felder) |
| FL-Aggregator → Modell-/Schema-Registry | Neue Modellversion (Artefakt + Metadaten); neue Schema-Version (pald_schema, falls genutzt) | Abruf aktuell freigegebener Modell-/Schema-Versionen |
| FreshLens-App ↔ Tipps/Rezepte-Service (optional) | Lebensmittelklasse + Zustand (grenzwertig) | Lagerungs- oder Verwertungstipps, einfache Rezepte |
| FreshLens-App ↔ CO₂-Rechner (optional) | Lebensmittelklasse, geschätzte Menge | CO₂EinsparungsSchätzung (Info-Text oder Zahl) |
| Entwicklungsteam/Jury ↔ System (außerhalb Laufzeit) | Devpost-Inhalte, Doku, Video (kein Laufzeitfluss) | Präsentation/Artefakte (kein Laufzeitfluss) |

| Kanal / Schnittstelle | Richtung | Protokoll/Medium | Formate (Payload) | Zweck / Bemerkung |
| Kamera-/Datei-Import → Client | Nutzergerät → App | OS-Kamera/Dateidialog | JPEG/PNG (lokal) | Fotoaufnahme/-upload; verlassen das Gerät nicht |
| Klassifikation (lokal) | intern | InProcess (ondevice) | Tensor/NDArray im RAM | Ondevice Inferenz, kein Netz erforderlich |
| Client ↔ FL-Aggregator | bidirektional | HTTPS (REST/gRPC) | Binär (weights/gradients), JSON (Metriken, Rundeninfo), evtl. Protobuf | Senden von Updates; Empfangen globaler Modelle/Metriken; TLS Pflicht |
| Aggregator ↔ Modell-Registry | bidirektional | Filesystem / S3 (MinIO) / HTTPS | Modellartefakte (z. B. .pt/.onnx), JSON (Metadaten) | Versionierung, Abruf/Bereitstellung globaler Modelle |
| Client ↔ Tipps/Rezepte (optional) | bidirektional | HTTPS (REST) | JSON (Klasse/Zustand → Textliste) | Kann durch lokale Tabellen ersetzt werden |
| Client ↔ CO₂Rechner (optional) | bidirektional | HTTPS (REST) | JSON (Kategorie/Menge → Zahl/Text) | Kann lokal heuristisch geschehen |
| Telemetry (privacy-preserving) | Client → Aggregator | HTTPS | JSON (aggregierte KPIs, keine PII) | Optional für Demo-Dashboards |
| Crash-/ErrorLogs | Client → Aggregator | HTTPS | JSON (Fehlercodes, Stacktraces ohne PII) | Optional; Entwicklungszwecke |

| Fachliche Info | Technischer Kanal | Format | Verantwortlich |
| Foto des Lebensmittels | Kamera/Dateidialog (lokal) | JPEG/PNG | Client (FreshLens-App) |
| Klassifikation / Confidence / Heatmap | InProcess Rendering + UI | Tensor/NDArray → PNG/Canvas, JSON für Werte | Client |
| Nutzer-Feedback/Korrektur | UIEvent → lokale Logik | JSON (Label/Bestätigung) | Client |
| Federated Update (kein Bild) | Client → Aggregator (HTTPS/gRPC) | Gewichte/Gradienten (binär), Metriken (JSON) | Client sendet, Aggregator empfängt |
| Globales Modell | Aggregator → Client (HTTPS/gRPC) | Modellartefakt (.pt, .onnx, o. ä.) | Aggregator sendet, Client empfängt |
| Rundenergebnisse/Metriken | Aggregator → Client | JSON | Aggregator |
| SchemaPatch (optional) | Aggregator → Client | JSON (neue optionale Felder) | Aggregator |
| Tipps/Rezepte (optional) | Client ↔ Dienst (HTTPS) oder lokal | JSON / lokaler Lookup | Client, optional externer Dienst |
| CO₂Schätzung (optional) | Client ↔ Dienst (HTTPS) oder lokal | JSON / lokaler Lookup | Client, optional externer Dienst |

| Bereich | FreshLens (im Scope) | Nachbarsysteme (out of scope) |
| Datenerfassung | UI zum Foto-Upload; Bildvorverarbeitung lokal | Kameratreiber/OS |
| Inferenz | Ondevice Klassifikation; Confidence; Heatmap-Berechnung | — |
| Feedback | UI für „stimmt/stimmt nicht“; lokale Speicherung; Nutzung fürs lokale Feintuning | — |
| Federated Learning | ClientUpdates erzeugen/senden; Abruf globaler Modelle; einfache Trainingsplanung auf Clientseite | Aggregator: sichere Aggregation, Modellversionierung; Registry: Artefaktablage |
| Datenschutz | Keine Rohbild-Übertragung; Optin/out; DatenschutzHinweise in der App | Rechtliche Rahmenwerke, externe Audits |
| Tipps/Rezepte | Integration (lokal oder API); Anzeige in UI | Inhaltliche Kuratierung externer Dienste |
| CO₂Schätzung | Einfache Heuristik/Lookup oder API-Anbindung | Exakte Lebenszyklus-Analysen (LCA) |
| Betrieb | DemoSetup (lokal/Container) für Hackathon; Logs ohne PII | CloudInfrastruktur, MonitoringPlattformen, DDoSSchutz |
| Entwicklung/Doku | DevpostTexte, ArchitectureDoc, README, DemoVideo | DevpostPlattform selbst, Jurierungsprozess |

| Entscheidung | QZiele |
| EdgeInferenz + ONNX + Quantisierung | Q1, Q3, Q4 |
| Flower + FedAvg + TLS | Q2, Q6, Q7 |
| Strikte Schichten + Adapter | Q5, Q6 |
| GradCAM optional | Q8 |
| S3/MinIORegistry | Q6, Q5 |
| MetricsReporting pro Runde | Q3, Q6 |

| Name | Verantwortung |
| UI Layer | Aufnahme/Upload, Ergebnisanzeige (inkl. Confidence), HeatmapVisualisierung, Feedback („stimmt / stimmt nicht“), Consent/Optin/out, Settings. Streamlitbasiert im MVP. |
| Logic Layer | Orchestriert Pre-/Postprocessing, Inferenzaufrufe, Explainability, FeedbackVerarbeitung, MetrikErfassung und ruft Services (Model/FL/Registry) auf. |
| Service Layer | Adapter zu ONNXRuntime (Inferenz), Flower FLClient (Train/Send/Receive), ModelRegistry I/O (Lesen/Schreiben von Artefakten), optionale Tips/CO₂Adapter, Telemetry (PIIfrei). |
| Data Layer (Client) | Lokaler Cache für Modellartefakte/Metadaten, Settings, temporäre Tensoren/Heatmaps. Keine RohbildServerübertragung. |
| FL Aggregator (Server) | Rundenstart, Client Sampling, FedAvg Aggregation (optional DP/Clipping), Publikation von globalen Modellen und Metriken an Registry/Clients. |
| Model/Schema Registry | Persistente Versionierung von Modellen (z. B. model_v{round}.onnx) und Metriken (metrics_v{round}.json), optional S3/MinIOAblage. |
| Tips/Recipes Service (optional) | Liefert einfache Lagerungs-/Verwertungstipps; im MVP zulässig als lokaler Lookup statt externer API. |
| CO₂ Estimator (optional) | Schätzt vermiedene CO₂Äquivalente; im MVP ebenfalls als lokaler Lookup möglich. |

| Knoten | Umgebung | Enthaltene Bausteine | Bemerkungen |
| Client-Gerät (Smartphone, Tablet oder PC) | Lokale App (Browser oder native) | UI Layer, Logic Layer, Service Layer (ONNXRuntime, FL Client Adapter, Tips/CO₂ Adapter), Data Layer (lokaler Cache) | Offline-first; Inferenz & Heatmap lokal; Feedback-Speicher; FL-Deltas bei Opt-in |
| FL Aggregator | Server oder lokale VM/Container | Aggregator-Logik (FedAvg, Metriken, DP optional), Client Manager, Model-Publisher | Hackathon: lokal in Docker; später: skalierbar in Cloud (z. B. Kubernetes) |
| Model-/Schema-Registry | Dateisystem oder S3/MinIO Storage | Artefakt- und Metadatenverwaltung | Hackathon: lokale Ordnerstruktur; später: Cloud-Storage mit Versionierung |
| Optionale Services | Optional lokal oder API-Endpunkt | Tips/Recipes Service, CO₂-Estimator | Hackathon: lokale Tabellen oder Mock-API |
| Demo-Dashboard | Browser, Streamlit oder anderes UI-Tool | Metrik-Visualisierung, Heatmaps | Hackathon: Teil des Client-UIs oder separater Container |

| Von | Nach | Kanal/Protokoll | Zweck |
| Client-App | FL Aggregator | HTTPS (REST/gRPC) | Übertragung von FL-Deltas & Empfang globaler Modelle |
| FL Aggregator | Registry | HTTPS/S3 API | Speichern/Abrufen von Modellen & Metriken |
| Client-App | Registry | HTTPS/S3 API | Abruf neuester Modellversion |
| Client-App | Optionale Services | HTTPS REST (oder lokal) | Tipps/Rezepte, CO₂-Schätzung |
| Client intern | Client intern | In-Process Calls | Preprocessing, Inferenz, Heatmap |

| Bereich | Auswahl | Begründung |
| Programmiersprache | Python ≥ 3.10 | Schnelle Entwicklung, breites CV/FLÖkosystem |
| UI | Streamlit ≥ 1.33 | „OneClick“-UX, schneller Prototyp |
| CV/ML Training | PyTorch ≥ 2.2, TorchVision | Transfer Learning, guter ONNXExport |
| EdgeInferenz | ONNX Runtime ≥ 1.17 | Portabel, schnell auf CPU, Quantisierung |
| Federated Learning | Flower (flwr) ≥ 1.8 | Einfache Clients/Server, Simulation möglich |
| Explainability | torchgradcam o. ä. | GradCAM/GradCAM++ |
| Artefaktablage | Dateisystem (lokal) / MinIO (S3) | Einfache Registry & Versionierung |
| Container | Docker / Docker Compose | Reproduzierbares DemoSetup, CloudPfad |
| Tests/CI | pytest, ruff/black, mypy, GitHub Actions | Qualitätssicherung, schnelle Checks |

| Schlüssel | Beispiel | Zweck |
| FL_ENDPOINT | https://localhost:8443 | AggregatorURL |
| FL_TOKEN | secret-token | ClientAuth |
| REGISTRY_URI | file:///models/ bzw. s3://freshlens/ | Artefaktablage |
| MODEL_PATH | ~/.freshlens/models/model.onnx | EdgeModellpfad |
| HEATMAP_ENABLED | true | Explainability Toggle |
| QUANTIZE_INT8 | true | Modellkompression |
| BATCH_SIZE | 8 | Lokales FineTuning |
| MAX_INFER_MS | 3000 | UXBudget |
| TLS_CERT_PATH | /etc/certs/fullchain.pem | HTTPS Zertifikat (cloud) |

| Phase | Ort | Inhalt | Retention/Regeln |
| Aufnahme | Gerät | JPEG/PNG im RAM | keine ServerPersistenz |
| Preprocess | Gerät | Tensoren | flüchtig |
| Inferenz | Gerät | OutputVektoren | flüchtig |
| Anzeige | Gerät | Label+Confidence (+Heatmap) | UICache optional |
| Feedback | Gerät | Label/Korrektur | lokal puffern |
| FLUpdate | Gerät→Server | Delta + Metriken (keine Bilder) | Server speichert nur global aggregiert |
| Registry | Server/Storage | GlobalModel + Metrics | versioniert; keine PII |

| ID | Entscheidung | Alternativen | Begründung | Status | Datum |
| AD-01 | Programmiersprache: Python ≥ 3.10 | Java, JavaScript/Node.js | Python bietet breite CV/ML-Bibliotheken, schnelles Prototyping, direkte Integration von PyTorch, Flower, ONNX Runtime. | Festgelegt | 2025-08-10 |
| AD-02 | ML-Framework: PyTorch für Training + ONNX Runtime für Inferenz | TensorFlow + TFLite, OpenVINO | PyTorch bietet flexible Entwicklung, ONNX ermöglicht portables, schnelles Edge-Deployment. | Festgelegt | 2025-08-10 |
| AD-03 | Federated Learning-Framework: Flower | TensorFlow Federated, PySyft | Flower ist leichtgewichtig, Python-basiert, unterstützt Simulation und reales FL, geringe Einstiegshürde. | Festgelegt | 2025-08-10 |
| AD-04 | Architekturmuster: Schichtenarchitektur (UI, Logic, Service, Data) | Monolithische Struktur, Clean Architecture | Ermöglicht klare Trennung, schnelle Anpassung, Austauschbarkeit einzelner Services (z. B. FL-Adapter). | Festgelegt | 2025-08-10 |
| AD-05 | Privacy-by-Design: Rohbilder verlassen nie das Endgerät | Zentrale Bildverarbeitung | Maximale DSGVO-Konformität, erhöht Vertrauen, erleichtert internationale Skalierung. | Festgelegt | 2025-08-10 |
| AD-06 | Erklärbarkeit (Grad-CAM optional) | Keine XAI, LIME, SHAP | Grad-CAM ist für CNNs leicht zu implementieren, visuell verständlich, geringe Integrationstiefe. | Festgelegt | 2025-08-10 |
| AD-07 | Quantisierung: INT8 für Edge-Modelle | FP16, FP32 | INT8 reduziert Modellgröße und Latenz, erhält für den Use Case ausreichende Genauigkeit. | Festgelegt | 2025-08-10 |
| AD-08 | Offline-First: Lokale Inferenz immer möglich | Cloud-only Prediction | Unabhängigkeit von Netzwerk, bessere UX, für Nachhaltigkeitsargument wichtig. | Festgelegt | 2025-08-10 |
| AD-09 | Deployment Hackathon: Docker-Compose | Manuelles Starten, Kubernetes | Reproduzierbare Demo-Umgebung, einfache Simulation mehrerer Clients. | Festgelegt | 2025-08-10 |
| AD-10 | Deployment später: Cloud-native (Kubernetes) | Bare-metal, Serverless | Skalierbarkeit für tausende Clients, Flexibilität für Updates. | Geplant | 2025-08-10 |
| AD-11 | Modell-Registry: MinIO/S3 API | Git LFS, Artefakte im Code | Saubere Versionierung, schnelles Verteilen, kompatibel mit Cloud-CDN. | Festgelegt | 2025-08-10 |
| AD-12 | Kommunikation Client↔Aggregator: HTTPS REST (MVP) | gRPC-only | REST ist im Hackathon einfacher zu debuggen, gRPC später für Effizienz möglich. | Festgelegt | 2025-08-10 |
| AD-13 | Sicherheitsmodell MVP: Bearer Token | mTLS, OAuth2/OIDC | Für Hackathon ausreichend, später erweiterbar auf mTLS/OIDC. | Festgelegt | 2025-08-10 |
| AD-14 | FL-Deltas: komplette Gewichte oder LoRA-Adapter | Nur komplette Gewichte | LoRA-Adapter reduzieren Netzlast, beschleunigen Runden, flexibel umschaltbar. | Festgelegt | 2025-08-10 |
| AD-15 | Explainability-Auslösung: On-demand / bei „grenzwertig“ | Immer anzeigen | Spart Rechenzeit, Heatmap nur wenn relevant. | Festgelegt | 2025-08-10 |
| AD-16 | UI-Technologie: Streamlit | React/Next.js, Qt | Ermöglicht sehr schnellen Prototyp mit minimalem Frontend-Aufwand. | Festgelegt | 2025-08-10 |
| AD-17 | Lizenz: Open Source (MIT oder Apache 2.0) | Proprietär | Fördert Nachnutzung, erleichtert Community-Beiträge, kompatibel mit Hackathon-Vorgaben. | Geplant | 2025-08-10 |
| AD-18 | Mobile-Variante: PWA (später) | Native Apps | PWA reduziert Plattformaufwand, schnelle Verfügbarkeit, offlinefähig. | Geplant | 2025-08-10 |
| AD-19 | Demo-Dashboard: Streamlit | Grafana, custom Webapp | Integration in bestehendes UI, keine separate Hosting-Logik nötig. | Festgelegt | 2025-08-10 |
| AD-20 | Performance-Ziele: Inferenz ≤ 3 s, Modell ≤ 100 MB, FL-Runde ≤ 10 s | Keine festen Budgets | Garantiert Jury- und UX-Anforderungen, messbar für Devpost-Impact. | Festgelegt | 2025-08-10 |

| ID | Kategorie | Anforderung (kurz) | Beschreibung & Begründung | Akzeptanzkriterium / Messgröße | Prio |
| QF-01 | Funktionale Eignung | Klassifikation 3 Klassen | Lebensmittel als frisch / grenzwertig / verdorben klassifizieren. | API liefert label ∈ {fresh,borderline,spoiled} + confidence ∈ [0,1]. | 🟢 |
| QF-02 | Funktionale Eignung | Explainability optional | Heatmap (GradCAM) auf Wunsch anzeigen. | Heatmap generierbar für letzte Inferenz; UIToggle vorhanden. | 🟠 |
| QS-01 | Sicherheit/Privacy | Kein Rohbild verlässt das Gerät | PrivacybyDesign, FL nur mit Deltas. | In System/NetzwerkAudit: kein Endpoint für BildUpload; nur Deltas/Metriken. | 🟢 |
| QS-02 | Sicherheit/Transport | TLSgeschützte FLKommunikation | Client↔Aggregator immer TLS. | Handshake erzwungen; Verbindungsversuch ohne TLS schlägt fehl. | 🟢 |
| QS-03 | Recht/Compliance | DSGVOKonformität & Optin/out | Einwilligung für FL; jederzeit widerrufbar. | UIDialog vorhanden; Widerruf stoppt Updates sofort (LogNachweis). | 🟢 |
| QU-01 | Usability | OneClick UX | Foto → Ergebnis ohne Formulare. | ≤ 1 Interaktion bis Ergebnis; keine Pflichtfelder. | 🟢 |
| QU-02 | Usability | ErgebnisFeedback | „Stimmt / stimmt nicht“ & Korrektur möglich. | UIControls vorhanden; Ereignisse werden lokal verarbeitet. | 🟢 |
| QE-01 | Performance | Inference ≤ 3 s | Lokal, 95Perzentil, CPUfähig. | Messung über 100 Bilder: p95 ≤ 3000 ms. | 🟢 |
| QE-02 | Performance | FLRunde ≤ 10 s (Demo) | Simulierte Clients im Hackathon. | Runde (Start→Publikation) ≤ 10 s bei N≈5–10. | 🟢 |
| QE-03 | Ressourcen | Modell ≤ 100 MB | Für Download/Mobile. | Artefaktgröße (ONNX) ≤ 100 MB (quantisiert). | 🟢 |
| QA-01 | Genauigkeit | Top1 Accuracy ≥ 80 % | HackathonDatensatz. | Validierung: Accuracy ≥ 0,80. | 🟢 |
| QA-02 | Genauigkeit | Kontinuierliche Verbesserung | FLRunden erhöhen/halten Accuracy. | Nach ≥3 Runden: ΔAccuracy ≥ 0 (nicht schlechter). | 🟡 |
| QR-01 | Zuverlässigkeit | OfflineFirst | Inferenz ohne Internet funktionsfähig. | Netz getrennt → Klassifikation weiterhin möglich. | 🟢 |
| QR-02 | Robustheit | Fehlerhafte Bilder | Keine Abstürze; klare Fehlermeldung. | „no_food_detected“/„low_confidence“ → UIHinweis. | 🟡 |
| QM-01 | Änderbarkeit | Austauschbare Modelle | Modellwechsel ohne UIÄnderung. | AdapterInterface; SmokeTest lädt neues Modell erfolgreich. | 🟡 |
| QM-02 | Änderbarkeit | FLFramework austauschbar | Flower ↔ TFF via Adapter. | Integrationstest mit TFFStub möglich. | 🟡 |
| QSc-01 | Skalierbarkeit | Trennung Aggregator/Registry/UI | CloudDeployment möglich. | ComposeProfile; K8sManifeste optional. | 🟡 |
| QP-01 | Portabilität | CPUOnly lauffähig | Keine GPUPflicht. | CIJob „CPU smoke infer“ grün. | 🟢 |
| QI-01 | Interoperabilität | S3/MinIOkompatible Registry | Artefakte & Metadaten verwalten. | GET latest/PUT version funktionieren gegen MinIO. | 🟡 |
| QX-01 | Erklärbarkeit | Confidence/Heatmap | Vertrauen erhöhen. | UI zeigt Confidence; Heatmap optional. | 🟠 |
| QN-01 | Nachhaltigkeit | CO₂Hinweis (optional) | Motivation/Impact. | UIKachel optional; lokale Heuristik zulässig. | 🟠 |
| QO-01 | Observability | DemoMetriken sichtbar | Runden/Accuracy/Latenz. | LiveKacheln im DemoDashboard. | 🟡 |
| QT-01 | Testbarkeit | InferSmoke, FLSim, Perf | Verlässliche MVPQualität. | CI: 3 Stufen grün (unit/infer/perf). | 🟡 |

| ID | Titel | Beschreibung / Manifestation | Auslöser / Indikatoren | Auswirkung | P | S | R | Gegenmaßnahmen (präventiv) | Contingency (Notfallplan) | Owner | Status | Horizont |
| R01 | Latenz > 3 s | Inferenz auf schwachen CPUs überschreitet p95Ziel | Testläufe >3 s, thermales Throttling | Schlechte UX, DemoEindruck leidet | mittel | hoch | hoch | INT8Quantisierung, 224px Input, ONNX Runtime, Heatmap async | Fallback: Ergebnis ohne Heatmap, Hinweis „Gerät langsam“ | Tech Lead | offen | H |
| R02 | Accuracy < 80 % | Validierung im HackathonDatensatz bleibt unter Ziel | Domain Shift, zu kleiner Datensatz | Glaubwürdigkeit leidet, schlechtere Demo | mittel | hoch | hoch | TransferLearning mit geeigneter Basis (FoodModel), Data Augmentations, einfache Kalibrierung | Kommunizieren als MVP, Heatmap + Confidence erhöhen Vertrauen | ML Lead | offen | H |
| R03 | FLRunde > 10 s | Simulierte Clients + Aggregation dauern zu lange | Zu große Deltas, zu viele Steps | Demo wirkt träge, wenig „Aha“ | mittel | mittel | mittel | LoRA/AdapterDeltas, wenige lokale Steps, Client Sampling 10–20 % | Live auf 3–5 Clients reduzieren, Metriken vorpuffern | FL Lead | offen | H |
| R04 | LiveDemo bricht ab | Netzwerk/Hardware fällt während Pitch aus | WLANAusfall, LaptopHänger | Präsentation gefährdet | mittel | hoch | hoch | OfflineFirst pflegen, DemoSkript üben, lokale Simulation, Akku voll | BackupVideo + Screenshots, 2. Gerät als HotStandby | PM | offen | H |
| R05 | Kein Lebensmittel erkennbar | Viele Bilder mit „no_food_detected“ | Unschärfe/Beleuchtung | Frust, falscher Eindruck | mittel | mittel | mittel | Robustere PreprocessingChecks, klare UIHinweise zur Aufnahme | AutoRetry mit mehr LichtHinweis, Beispielbild anzeigen | UX | offen | H |
| R06 | Datenschutzverletzung durch Fehlkonfig | Unbeabsichtigter BildUpload, Logs mit PII | Falsche Endpoints, DebugLogs | Reputationsschaden | niedrig | hoch | hoch | Kein BildEndpoint, LogScrubber, SecurityCheckliste, TLS erzwingen | Sofortiger BuildRollback, Audit, Statement | Security | offen | H |
| R07 | FLPoisoning | Böswillige Updates manipulieren globales Modell | Offene Teilnahme, fehlende Plausibilisierung | AccuracyDrop, Backdoors | niedrig | hoch | mittel | Client Sampling, Clipping, einfache AusreißerChecks (Loss/Norm) | Runde verwerfen, Version rollback | FL Lead | offen | K |
| R08 | PrivacyLeak via Gradienten | Rückschluss auf Trainingsdaten aus Deltas | Modellinversion in Theorie | Datenschutzbedenken | niedrig | hoch | mittel | DPRauschen σ, Clipping; Teilnahme nur Optin | DP standardmäßig aktivieren, InfoText | Security | offen | K |
| R09 | ModellSwap fehlschlägt | Defekter Download/Hash, Inkompatibilität | Abbruch beim Laden | App nicht nutzbar | niedrig | mittel | niedrig | HashVerify, atomarer Swap, KompatCheck (Opset) | Rollback auf v1 | Tech Lead | offen | K |
| R10 | Lizenz/DatensatzCompliance | Datensätze/Icons nicht lizenziert | Unklare Herkunft | Rechtliches Risiko | niedrig | hoch | mittel | Nur frei lizenziert, Lizenzdateien beilegen, Credits | Entfernen, ersetzen, Nachlizenzierung | PM | offen | H |
| R11 | Energieverbrauch / Akku | Ondevice FineTuning leert Akku | Lange Sessions | Abbruch, negatives Feedback | mittel | mittel | mittel | Steps begrenzen, train nur am Strom / per Toggle | FineTuning default off im Demo | FL Lead | offen | K |
| R12 | Bias/Datensatzlücken | Bestimmte Lebensmittel/Kontexte fehlen | Starkes Domain Shift | Falsche Ergebnisse | mittel | mittel | mittel | Kuratierte MVPKlassen, Augmentation, KlartextDisclaimer | Feedback sammeln, Nachtrainieren | ML Lead | offen | K |
| R13 | RegistryKorruption | Artefakte/Metadaten inkonsistent | FileLocking, Schreibfehler | Keine Updates möglich | niedrig | mittel | niedrig | WriteTemp→Move, VersionFile, Backups | Lokaler Fallback, v1 weiter nutzen | DevOps | offen | K |
| R14 | TLSFehlkonfig | Zertifikat/Port falsch | 4xx/HandshakeFehler | FLRunden scheitern | niedrig | mittel | niedrig | Selfsigned korrekt, certPfad via ENV, E2ETest | HTTPFallback nur in DemoOffline | Security | offen | H |
| R15 | Adversarial/Sticker | Gezielt manip. Bilder täuschen Modell | Selten im Alltag | Falsche Klassifikation | niedrig | mittel | niedrig | Strong Augmentations, ConfThresholds | Hinweis „Bei Zweifel: Geruch/Verfallsdatum prüfen“ | ML Lead | akzeptiert | M |
| R16 | Team/TimeRisk | Wenig Ressourcen, harte Deadline | Ausfall, Mehraufwand | MVP unvollständig | mittel | hoch | hoch | Scope strikt (MVP), Daily Sync, klare Rollen | NichtKernFeatures streichen (CO₂, Gamification) | PM | offen | H |
| R17 | AppStore/Packaging | Mobile Packaging dauert | Signaturen/Policies | Verzögerung | mittel | mittel | mittel | PWA/Browser für MVP, später native | Demo im Browser | PM | offen | H |
| R18 | Health/SafetyMissbrauch | Nutzer verlässt sich blind auf App | Falsches Essen → Übelkeit | ImageSchaden | niedrig | hoch | mittel | Disclaimer: „Kein Ersatz für Sinne/Datum“, Confidence anzeigen | UXHinweis bei „grenzwertig“ + Tipps | UX | offen | H |
| R19 | Containergröße/ColdStart | Images zu groß → langsamer Start | Viele Dependencies | Demo verspätet | mittel | mittel | mittel | Multistage Build, SlimBase, WheelsCache | Vorab warm starten | DevOps | offen | H |
| R20 | Observability lückenhaft | Keine Metriken in Demo | Keine Transparenz | Jury überzeugt schwerer | mittel | mittel | mittel | DashboardKacheln (Accuracy, Runde, Latenz) | Statisches „Letzte Runde“-Paneel | PM | offen | H |

| ID | Bereich | Schuldenbeschreibung | Ursache | Auswirkung/Risiko | Workaround (jetzt) | Behebungsschritte | Aufwand | Priorität | Zielversion |
| TD01 | Security | Nur BearerToken, kein OIDC/mTLS | MVPTempo | Auth schwächer, Schlüsselmanagement | Secret aus ENV, kurze TTL | OIDC Provider integrieren, mTLS für Clients | 2–4 PT | hoch | v0.2 |
| TD02 | Privacy | Secure Aggregation fehlt | Komplexität | Pot. MetadatenLeak | DP+Clipping aktiv | SALib evaluieren, Median/Krum optional | 5–8 PT | mittel | v0.3 |
| TD03 | Explainability | Heatmap ohne BudgetLimiter | Einfachheit | CPUSpikes, Latenz | AsyncToggle | RateLimit & BatchSize deckeln | 1–2 PT | mittel | v0.2 |
| TD04 | Tests | E2E/Lasttests rudimentär | Zeitdruck | Regressionsrisiko | Manuelle SmokeTests | Pytest E2E + LoadSim in CI | 3–5 PT | hoch | v0.2 |
| TD05 | CI/CD | Keine GatePolicy für ModellRelease | Fokus Demo | Schlechte Version live möglich | Manuelle Freigabe | Accuracy/Latenz Gates in CI | 2–3 PT | hoch | v0.2 |
| TD06 | Data Ops | Kein DVC/MLflow Tracking | MVP | ReproLücken | Readme + Ordnerdisziplin | DVC + MLflow/Weights&Biases | 4–6 PT | mittel | v0.3 |
| TD07 | Registry | Filesystem ohne ChecksumsIndex | Einfachheit | Korruptionsrisiko | Hash beim Swap | Index.json + GC + Backup | 2–3 PT | mittel | v0.2 |
| TD08 | UX/A11y | Keine WCAGPrüfung | Zeit | Barrieren möglich | Kontrast/Farbcode „ok“ | Schnelltest + ScreenreaderLabels | 1–2 PT | mittel | v0.2 |
| TD09 | i18n | Nur Deutsch/Englisch hartkodiert | Tempo | Aufwand bei IntlRollout | config.py Texte | i18nLayer (gettext) | 2–3 PT | niedrig | v0.3 |
| TD10 | Mobile | Keine native App/Bundling | MVP Web | Kein StoreRollout | PWA nutzen | Capacitor/Flutter Pfad klären | 5–10 PT | mittel | v0.4 |
| TD11 | Perf | Kein automatisches QuantPipeline | Manuell | Inkonsistente Artefakte | Oneoff Skript | MakeTargets: export→quant→verify | 2–3 PT | hoch | v0.2 |
| TD12 | Logging | Uneinheitliches ErrorSchema | Prototyping | Diagnose erschwert | Minimal Codes | FehlerTaxonomie + JSON Logs | 1–2 PT | mittel | v0.2 |
| TD13 | FL | Keine robuste AusreißerDetektion | Fokus Demo | Angriffsfläche | Clip+LossFilter | zScore/NormFilter, Median | 3–4 PT | mittel | v0.3 |
| TD14 | Security | ThreatModel fehlt (STRIDE) | Zeit | Blind Spots | Checkliste | MiniTMWorkshop + Issues | 1–2 PT | hoch | v0.2 |
| TD15 | Build | DockerImages zu groß | Default Base | ColdStart langsam | Prewarm | Multistage + Slim, Cache | 2–3 PT | mittel | v0.2 |
| TD16 | Observability | Kein Prom/OTel Export | MVP | Geringe Sichtbarkeit | StreamlitKacheln | Prom Exporter + Grafana (cloud) | 3–4 PT | mittel | v0.3 |
| TD17 | ErrorUX | Keine OfflineBanner/RetryPolicy | Fokus Flow | Verwirrung bei FL | SnackbarHinweis | Globaler OfflineBanner + Retry | 1–2 PT | mittel | v0.2 |
| TD18 | Legal | Keine formale DPIA/Datenschutzhinweise Langform | Zeit | ComplianceLücke | Kurzinfo in UI | DPIALight + Langtext verlinken | 2–3 PT | hoch | v0.2 |
| TD19 | Safety | Kein standardisierter DisclaimerText | UX | Haftungsrisiko | Einfache Note | Juristisch geprüfter Text | 1 PT | hoch | v0.2 |
| TD20 | Datasets | Unvollständige Klassenabdeckung | MVP | Bias/Fehler | Kuratierte Liste | Datensatzplan v0.2 → v0.3 | 3–6 PT | mittel | v0.3 |

| Punkt | Prüfen | OK |
| Internet / WLAN stabil? | Falls online-Demo. Alternativ: Offline-Demo bereit. | ☐ |
| Aggregator läuft? | Logs zeigen Round started, erreichbar via API. | ☐ |
| Model Registry erreichbar? | GET latest liefert Version, Hash passt. | ☐ |
| Client-App startet fehlerfrei | Keine Exceptions im Log; UI lädt in <3 s. | ☐ |
| Fotoaufnahme + Klassifikation | p95 ≤ 3 s; plausibles Label. | ☐ |
| Heatmap optional | Aktivierbar, async, Ergebnis plausibel. | ☐ |
| Feedback-Button | „Stimmt nicht“ + Korrektur speicherbar. | ☐ |
| FL-Runde Simulation | 3–5 Clients, Runde ≤ 10 s, Accuracy-Anzeige. | ☐ |
| Keine Rohbild-Transfers | Netzwerktrace: nur Deltas/Metriken. | ☐ |
| Backup-Video | Lokal abspielbar, zeigt wichtigsten Flow. | ☐ |

| Punkt | Prüfen | OK |
| Elevator Pitch sitzt | „Wir sparen Essen – und eure Daten bleiben privat“ in <15 s. | ☐ |
| Motivation klar | Lebensmittelverschwendung + Datenschutz → starke Verbindung. | ☐ |
| Storyline flüssig | Einleitung → Problem → Lösung → Demo → Impact → Ausblick. | ☐ |
| Impact-Zahlen parat | 1 Mrd. Tonnen Abfall/Jahr, CO₂-Ersparnis. | ☐ |
| Demo-Skript geübt | Wer klickt? Wer redet? Kein Herumprobieren. | ☐ |
| Fragen antizipiert | Technisch: FL, Privacy, Genauigkeit; Business: Zielgruppe, Markt. | ☐ |

| Punkt | Prüfen | OK |
| Offline-Demo möglich | Aggregator/Registry lokal, Clients im Compose. | ☐ |
| Screenshots im Deck | Für jeden Schritt ein Screenshot. | ☐ |
| Backup-Gerät | Laptop/Tablet mit identischer Umgebung. | ☐ |
| Fallback-Video | 2–3 min, Fullscreen-ready, Audio getestet. | ☐ |

| Punkt | Prüfen | OK |
| Code im Repo vollständig | Readme, Lizenz, Build-Instruktionen. | ☐ |
| Architektur-Doku | PDF/Markdown, Diagramme. | ☐ |
| Demo-Video | <3 min, klare Story, Untertitel empfohlen. | ☐ |
| Screenshots | Für Devpost-Gallery optimiert. | ☐ |
| Lizenz-Check | Keine urheberrechtlich geschützten Assets ohne Erlaubnis. | ☐ |
| Team-Credits | Alle Mitwirkenden benannt. | ☐ |

| Begriff | Definition |
| Accuracy (Top-1) | Anteil der Bilder, deren vorhergesagte Klasse exakt der wahren Klasse entspricht. |
| Aggregator (FL) | Zentrale Komponente, die Modell-Updates (Deltas) von Clients sammelt und zu einem globalen Modell aggregiert. |
| CO₂-Estimator | Modul oder Service, der auf Basis der Lebensmittelklasse und Menge den vermiedenen CO₂-Ausstoß schätzt. |
| Confidence Score | Maß für die Sicherheit des Modells in seiner Vorhersage, zwischen 0 und 1. |
| Data Layer | Schicht der Anwendung, die persistente Daten wie Modelle, Konfigurationen oder Feedback speichert. |
| Delta (FL) | Unterschied zwischen lokal trainiertem Modell und Basisversion, übertragen statt Rohdaten. |
| DPIA | Data Protection Impact Assessment (Datenschutz-Folgenabschätzung). |
| Edge-Inferenz | Ausführung des ML-Modells direkt auf dem Endgerät (Client) statt auf einem Server. |
| Explainability / Grad-CAM | Verfahren zur Visualisierung relevanter Bildbereiche, die zur Klassifikation beitragen. |
| Federated Learning (FL) | Verteilte Trainingsmethode, bei der nur Modell-Updates (Deltas) übertragen werden, nicht die Trainingsdaten selbst. |
| Flower (flwr) | Open-Source-Framework für Federated Learning in Python. |
| Heatmap | Farbliche Überlagerung auf einem Bild, die anzeigt, welche Regionen für die Entscheidung wichtig waren. |
| Inference | Ableitung einer Vorhersage durch ein trainiertes Modell. |
| Int8-Quantisierung | Technik zur Modellkompression, die Gewichte von 32-Bit auf 8-Bit reduziert, um Speicher und Laufzeit zu optimieren. |
| LoRA | Low-Rank Adaptation – Methode zum Training kleiner Adapter-Module statt des gesamten Modells. |
| MVP | Minimum Viable Product – minimale funktionsfähige Version einer Anwendung. |
| ONNX | Open Neural Network Exchange – standardisiertes Modellformat für den plattformübergreifenden Einsatz. |
| ONNX Runtime | Performante Laufzeitumgebung für ONNX-Modelle, optimiert für verschiedene Hardware. |
| Opt-in / Opt-out | Mechanismus, mit dem Nutzer:innen die Teilnahme am FL aktivieren bzw. deaktivieren können. |
| p95 (95-Perzentil) | Wert, unterhalb dessen 95 % der gemessenen Ergebnisse liegen (z. B. Inferenzzeit). |
| PWA | Progressive Web App – Web-App, die offline-fähig ist und sich wie eine native App verhält. |
| Registry | Speicher/Verwaltung für Modellartefakte und deren Metadaten. |
| Round (FL) | Zyklus im Federated Learning, in dem alle ausgewählten Clients Updates liefern und das globale Modell neu berechnet wird. |
| Secure Aggregation | Kryptographische Technik, um Modell-Updates so zu aggregieren, dass der Server keine Einzelbeiträge einsehen kann. |
| Streamlit | Python-Framework zur schnellen Erstellung interaktiver Web-Apps für Daten- und ML-Projekte. |
| TLS | Transport Layer Security – Protokoll zur gesicherten Datenübertragung im Internet. |
