# 📝 Installation Notes

## ✅ Common Warnings (Safe to Ignore)

### "Yanked version" Warning

If you see:
```
WARNING: The candidate selected for download or install is a yanked version
```

**This is SAFE to ignore!** The installation will work fine. 

"Yanked" just means the package maintainer marked an old version as having a minor issue (usually documentation or metadata). The package still works perfectly.

---

## 🔧 What Was Fixed

I've updated `email-validator` from 2.1.0 to 2.1.1 in `requirements.txt` to avoid this warning in future installations.

---

## 📦 Installation Process

When you run:
```bash
pip install -r requirements.txt
```

You might see various warnings. Here's what's normal:

### ✅ Safe Warnings (Ignore These)
- "Yanked version" - Package works fine
- "Using cached" - Good! Faster installation
- "Requirement already satisfied" - Already installed
- "Building wheel" - Normal compilation process

### ⚠️ Real Errors (Need Attention)
- "Could not find a version" - Package not available
- "ERROR: Failed building wheel" - Missing system dependencies
- "Permission denied" - Need admin/sudo rights

---

## 🐛 Troubleshooting Installation Issues

### Issue: "Microsoft Visual C++ required" (Windows)

**Solution:**
1. Download Visual C++ Build Tools: https://visualstudio.microsoft.com/visual-cpp-build-tools/
2. Or install via: `pip install --upgrade setuptools wheel`

### Issue: "Command 'gcc' failed" (Linux/Mac)

**Solution:**
```bash
# Ubuntu/Debian
sudo apt-get install build-essential python3-dev

# Mac
xcode-select --install
```

### Issue: "No module named 'numpy'"

**Solution:**
```bash
pip install numpy
pip install -r requirements.txt
```

### Issue: "Permission denied"

**Solution:**
```bash
# Use virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt

# OR install with --user flag
pip install --user -r requirements.txt
```

---

## 🚀 Recommended Installation Method

### 1. Use Virtual Environment (Best Practice)

```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

**Why?** Keeps packages isolated, avoids conflicts, easy to reset.

### 2. Upgrade pip First

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**Why?** Latest pip has better dependency resolution.

### 3. Install in Order (If Issues)

```bash
# Core dependencies first
pip install numpy scipy

# Then ML libraries
pip install torch scikit-learn

# Then audio libraries
pip install librosa soundfile sounddevice

# Finally, everything else
pip install -r requirements.txt
```

---

## 📊 Expected Installation Time

- **Fast Internet**: 2-5 minutes
- **Slow Internet**: 5-15 minutes
- **First Time (no cache)**: 10-20 minutes

Large packages:
- `torch` (~800 MB) - Takes longest
- `numpy`, `scipy` (~50 MB each)
- `librosa` (~20 MB)

---

## ✅ Verify Installation

After installation, verify everything works:

```bash
python -c "import torch; print('PyTorch:', torch.__version__)"
python -c "import librosa; print('Librosa:', librosa.__version__)"
python -c "import fastapi; print('FastAPI:', fastapi.__version__)"
```

Or run the verification script:
```bash
python verify_installation.py
```

---

## 🔄 Reinstall if Needed

If something goes wrong:

```bash
# Remove virtual environment
rm -rf venv  # Linux/Mac
rmdir /s venv  # Windows

# Start fresh
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
```

---

## 💡 Pro Tips

1. **Use Python 3.10 or 3.11** - Best compatibility
2. **Avoid Python 3.12** - Some packages not yet compatible
3. **Use virtual environments** - Always!
4. **Update pip first** - `pip install --upgrade pip`
5. **Check disk space** - Need ~2 GB free

---

## 📞 Still Having Issues?

1. Check Python version: `python --version` (need 3.10+)
2. Check pip version: `pip --version` (need 20.0+)
3. Try: `pip install --upgrade pip setuptools wheel`
4. Read error message carefully
5. Google the specific error
6. Check: START_HERE.md troubleshooting section

---

## 🎉 Success Indicators

Installation successful when:
- ✅ No ERROR messages (warnings are OK)
- ✅ All packages installed
- ✅ `python -c "import torch"` works
- ✅ `python verify_installation.py` passes

---

**Remember: Warnings are usually fine, errors need fixing!** ⚠️ vs ❌
