# AI README Generator for GitHub Projects

A lightweight Python tool that automatically analyzes a local project and generates a structured README file based on repository structure, configuration files, and detected project metadata.

This tool works **completely offline** and does not require any external API or internet connection.

---

# Overview

Writing README files is often repetitive and time-consuming, especially when creating many small projects or prototypes.

This tool automates the process by scanning a local project directory and generating a structured README based on:

- detected files  
- project structure  
- configuration files  
- dependencies  
- entrypoints  
- repository metadata  

The goal is to provide a **clean starting point README** that can be refined later.

---

# Features

- Automatic project structure scanning
- Detection of configuration and dependency files
- Basic dependency detection
- Entrypoint detection (`main.py`, `app.py`, `run.py`, `cli.py`, etc.)
- Structured README generation
- Offline execution (no API required)
- CLI interface for analyzing any local project
- Built-in validation of generated README files
- Safe fallback generation if analysis is incomplete

---

# How It Works

The tool analyzes a project using a modular pipeline:

```
project path
   ↓
scanner
   ↓
metadata extractor
   ↓
project analyzer
   ↓
README template generator
   ↓
validator
   ↓
README file writer
```

Each step is implemented as an independent module inside the `src/` directory.

---

# Installation

Clone the repository:

```bash
git clone https://github.com/your-username/ai-readme-generator.git
cd ai-readme-generator
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment.

Windows:

```bash
.venv\Scripts\activate
```

Linux / macOS:

```bash
source .venv/bin/activate
```

No additional dependencies are required for the offline version.

---

# Usage

Generate a README for a project folder:

```bash
python generate_readme.py ./my_project
```

Overwrite an existing generated README:

```bash
python generate_readme.py ./my_project --overwrite
```

Specify a custom output location:

```bash
python generate_readme.py ./my_project --output ./output/README.md --overwrite
```

---

# Example

Analyze a project:

```bash
python generate_readme.py ./example_project
```

Example output:

```
AI README Generator
===================
Mode: Offline
Analyzed project: ./example_project
Detected project name: Example Project
Detected project type: Python project
Relevant files scanned: 12
Dependencies detected: 3
Entrypoints detected: 1
Validation passed: True
README written to: ./example_project/README.generated.md
```

The generated file will appear as:

```
README.generated.md
```

---

# Generated README Structure

The generated README typically includes:

- Project title
- Overview
- Features
- Installation instructions
- Usage instructions
- Project structure summary
- Technologies used
- Notes and limitations

This provides a solid starting point for project documentation.

---

# Project Structure

```
ai-readme-generator/
│
├── generate_readme.py
├── requirements.txt
├── .gitignore
│
├── src/
│   ├── analyzer.py
│   ├── config.py
│   ├── extractor.py
│   ├── models.py
│   ├── scanner.py
│   ├── templates.py
│   ├── utils.py
│   ├── validators.py
│   └── writer.py
```

Each module is responsible for a specific stage of the analysis pipeline.

---

# Limitations

This tool relies on heuristic analysis of repository structure, so it has some limitations:

- It cannot fully understand complex project architectures
- It may not detect all dependencies in some cases
- It assumes conventional Python project layouts
- It may generate conservative usage commands when entrypoints are unclear

The generated README should be treated as a **starting template rather than final documentation**.

---

# Future Improvements

Possible extensions for the project include:

- optional AI-assisted README generation
- improved dependency detection
- support for multiple programming languages
- better project structure visualization
- GitHub repository integration
- automatic badge generation

---

# License

This project is released under the **MIT License**.