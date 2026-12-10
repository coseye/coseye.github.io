export interface ExperienceRole {
  company: string;
  location: string;
  title: string;
  period: string;
  summary: string;
  bullets: string[];
  statusNote?: string;
}

export interface SkillGroup {
  group: string;
  accent: 'cyan' | 'cobalt' | 'teal' | 'emerald' | 'indigo' | 'amber' | 'steel';
  items: string[];
}

export interface LabTrack {
  title: string;
  scope: string;
  horizon: string;
  accent: 'cyan' | 'cobalt' | 'teal' | 'emerald' | 'indigo' | 'amber' | 'steel';
}

export const profile = {
  name: 'Abhay Sharma',
  shortName: 'abhay sharma',
  headline: 'Applied Physics, AI & Systems Engineer',
  location: 'Mohali, Punjab, India',
  email: 'abhaysharma77334@gmail.com',

  // Public links & availability
  github: 'https://github.com/coseye',
  linkedin: '',
  resumeUrl: '/Abhay-Sharma-Resume.pdf',
  availability:
    'Open to research roles and freelance engineering work across applied AI, computer vision, and embedded systems.',

  bio: 'Physics honours graduate (multi-stage coilgun thesis) leading a 5-engineer AI and hardware team at Medoc Health. I build evaluation benchmarks, medical scan and lab-diagnostic classification pipelines, dermatology video-to-3D face scanning, and an ESP32-S3 wearable assistant for doctors—drawn to unlocking constrained hardware, stellarator fusion optimization, and computational neuroscience.',

  experience: [
    {
      company: 'Medoc Health',
      location: 'Mohali, Punjab',
      title: 'AI Team Lead',
      period: 'Apr. 2025 – Present',
      statusNote: 'Promoted from AI & Hardware Intern · Tenure since Mar. 2024',
      summary:
        'Leading a 5-engineer team (2 benchmarking/testing, 2 modeling, 1 data evaluation) owning system architecture, end-to-end flow, and evaluation criteria across medical AI and wearable hardware.',
      bullets: [
        'Engineered a wearable clinical assistant (camera + voice) for doctors—migrating from a bulky Raspberry Pi Zero 2 + Pi Camera 3 prototype back to an ESP32-S3 hybrid edge/cloud architecture, cutting capture-to-response latency from ~10s to ~2s.',
        'Built medical scan, lab-diagnostic classification, and handwritten prescription digitization pipelines (OCR + NLP) backed by structured test benchmarks.',
        'Architected a video-to-3D face scanning pipeline for skin dermatology—progressing from photogrammetry and neural surface reconstruction to Gaussian Splatting with controlled virtual-camera remeshing.',
        'Iterated a compact, manufacturable two-piece 3D-printed enclosure with sparse thermal scheduling, circuit assembly, and soldering before handoff to manufacturing.',
        'In development: leading architecture of an automated attendance system and AI assistance tools for radiology and diagnostic reporting.',
      ],
    },
    {
      company: 'Medoc Health',
      location: 'Mohali, Punjab',
      title: 'AI & Hardware Intern',
      period: 'Mar. 2024 – Apr. 2025',
      summary:
        'Designed validation protocols and bridged software computer-vision pipelines with embedded physical hardware.',
      bullets: [
        'Designed systematic testing protocols for computer vision pipelines and medical diagnostic reporting workflows.',
        'Assisted in bridging software AI models with physical embedded systems and sensor peripherals.',
        'Transitioned to AI Team Lead in April 2025 prior to B.Sc. graduation.',
      ],
    },
  ] satisfies ExperienceRole[],

  education: {
    institution: 'Chandigarh University',
    location: 'Mohali, Punjab',
    degree: 'Bachelor of Science (Honours) in Physics',
    period: 'Aug. 2021 – May 2025',
    coursework: [
      'Quantum Mechanics',
      'Statistical Physics',
      'Applied Electronics',
      'Calculus',
      'Electromagnetism',
    ],
    thesis: 'Multi-Stage Electromagnetic Coilgun — high-voltage capacitive discharge circuitry, sequential stage timing logic, and kinetic energy transfer.',
  },

  skills: [
    {
      group: 'Programming Languages',
      accent: 'cyan',
      items: ['Python', 'C / C++ (Embedded)', 'SQL', 'Bash'],
    },
    {
      group: 'AI & Computer Vision',
      accent: 'teal',
      items: ['PyTorch', 'TensorFlow', 'OpenCV', 'Scikit-Learn', 'NLP', 'OCR', '3DMM / 3D Reconstruction'],
    },
    {
      group: 'Hardware & Embedded',
      accent: 'indigo',
      items: ['ESP32-S3', 'Raspberry Pi Zero 2', 'Circuit Design', 'Soldering & Assembly', '3D Printing'],
    },
    {
      group: 'Systems & Workflow',
      accent: 'steel',
      items: ['Git / GitHub', 'Linux', 'Edge AI Optimization', 'Evaluation Harnesses'],
    },
  ] satisfies SkillGroup[],

  roadmapTracks: [
    {
      title: 'Medical & Document AI',
      scope: 'Multimodal asbestos screening research, clinical scan/lab classification benchmarks, and reproducible OCR evaluation.',
      horizon: 'Active',
      accent: 'emerald',
    },
    {
      title: 'Edge AI & Self-Updating Harnesses',
      scope: 'Small/pruned models operating on constrained hardware (ESP32-S3) and benchmark-driven harnesses that adapt specialization over time.',
      horizon: 'Active',
      accent: 'teal',
    },
    {
      title: 'Physics & Stellarator Fusion',
      scope: 'Computational optimization for stellarator magnetic-confinement geometry and interactive electromagnetic coilgun simulations.',
      horizon: 'Exploring',
      accent: 'indigo',
    },
    {
      title: 'Computational Neuroscience',
      scope: 'Comparing emergent representations in brains and neural nets, neural decoding from scans/electrodes, and BCI interfaces.',
      horizon: 'Exploring',
      accent: 'amber',
    },
  ] satisfies LabTrack[],
};
