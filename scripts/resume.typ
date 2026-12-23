// Abhay Sharma — General Resume (Typst @preview/basic-resume:0.2.10)
// Build from repo root: python3 scripts/generate-resume-pdf.py

#import "@preview/basic-resume:0.2.10": *

#show: resume.with(
  author: "Abhay Sharma",
  location: "Bangalore, India",
  email: "abhaysharma77334@gmail.com",
  github: "github.com/coseye",
  personal-site: "coseye.github.io",
  accent-color: "#000000",
  font: "New Computer Modern",
  font-size: 9.15pt,
  author-font-size: 20pt,
  paper: "us-letter",
  author-position: center,
  personal-info-position: center,
)

== Summary

Physics (Hons) graduate and AI Engineer with 2+ years building hospital-pilot medical AI (fine-tuning, RAG, calibration) and #box[*ESP32-S3*] wearables at *Medoc Health*, and 3D dermatology vision (*Edebo*) at *Kwasar Lab*.

== Experience

#work(
  title: "AI Engineer (Freelance)",
  location: "Chandigarh, India",
  company: "Kwasar Lab",
  dates: dates-helper(start-date: "Aug 2026", end-date: "Nov 2026"),
)
- Architected *Edebo*, a video-to-3D face pipeline—moving from photogrammetry to *3D~Gaussian~Splatting* + virtual-camera remeshing and dropping redundant frame reordering for *\~3-minute* clinical meshes (*clinic pilot*).
- Handled recurring AI and computer-vision tasks with the team, scoping feasibility, pipelines, and evaluation.

#work(
  title: "AI Engineer",
  location: "Chandigarh, India",
  company: "Medoc Health",
  dates: dates-helper(start-date: "Apr 2025", end-date: "Aug 2026"),
)
- Worked with a *5-engineer team* (2 benchmarking, 2 modeling, 1 data evaluation) on system architecture, release gates, and rollout across three *hospital-pilot* product lines.
- Engineered *Medoc Sync*, a wearable camera/voice assistant for doctors—migrating from Raspberry Pi Zero 2 to an *ESP32-S3* hybrid edge/cloud architecture and cutting latency from *\~10s to \~2s*.
- Built prescription digitization (*OCR + NLP*) for Medoc Sync combining handwriting OCR with doctor–patient conversation context (*94% semantic similarity*) and clinician correction logging, alongside lab-diagnostic classification pipelines.
- Worked on *MedGemma 4B* fine-tuning for diagnostic imaging (*X-ray and ECG* in hospital pilots, MRI in development) with specialist model routing (musculoskeletal abnormality at *0.894 AUROC*) and idle-watchdog GPU serving keeping inference *\<1s*.
- Contributed to a clinical Q&A RAG assistant over *380 medical textbooks* whose re-architected ingestion cut parsing from 5 minutes to 40 seconds per book (*7.5× speedup*).
- Built evaluation harnesses and calibration release gates (*ECE ≤ 0.05*, *triage recall ≥ 0.95*) before clinical release.
- Designed a compact two-piece *3D-printed enclosure* with sparse thermal scheduling, soldering, and assembly for manufacturing.

#work(
  title: "AI & Hardware Intern",
  location: "Chandigarh, India",
  company: "Medoc Health",
  dates: dates-helper(start-date: "Mar 2024", end-date: "Apr 2025"),
)
- Designed systematic testing protocols for computer vision pipelines and medical diagnostic workflows.
- Bridged AI models with embedded hardware and sensor peripherals across early clinical prototypes.

== Projects

#project(
  role: "Multi-Stage Electromagnetic Coilgun",
  name: "B.Sc. (Hons) Physics Thesis",
  dates: "May 2025",
)
- Designed and built a multi-stage linear reluctance accelerator with high-voltage capacitive discharge banks, optical gate sensing, sequential stage-timing logic to mitigate suck-back, and flyback (_dI/dt_) protection.

#project(
  role: "Multimodal Screening for Asbestos-Related Pulmonary & Pleural Disease",
  name: "Research Architecture",
  dates: "Nov 2026",
)
- Designed a missingness-aware clinical triage architecture combining occupational history, symptoms, chest radiographs (ILO-aligned), HRCT, and ultrasound with input QC gating, patient-level splits, and explicit abstention.

== Skills

- *Languages*: Python, C / C++ (Embedded), SQL, Bash
- *AI / ML & Vision*: PyTorch, TensorFlow, OpenCV, Scikit-Learn, Fine-Tuning (MedGemma 4B), RAG, OCR, NLP, Multimodal ML, 3D~Gaussian~Splatting, Photogrammetry, 3DMM, Evaluation & Calibration (ECE)
- *Hardware & Embedded*: ESP32-S3, Raspberry Pi Zero 2, Circuit Design, Soldering & Assembly, 3D~Printing
- *Systems & Infra*: Edge AI Optimization, Hybrid Edge/Cloud, Evaluation Harnesses, Linux, Git / GitHub

== Education

#edu(
  institution: "Chandigarh University",
  location: "Mohali, Punjab",
  dates: dates-helper(start-date: "Aug 2021", end-date: "May 2025"),
  degree: "B.Sc. (Honours) in Physics",
)
- *Core Coursework*: Quantum Mechanics, Statistical Physics, Electromagnetism, Applied Electronics, Calculus.
