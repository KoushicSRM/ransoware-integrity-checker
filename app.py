import streamlit as st
import hashlib

st.set_page_config(page_title="Ransomware Integrity Checker (Web Demo)", layout="centered")

def sha256_bytes(data: bytes):
    h = hashlib.sha256()
    h.update(data)
    return h.hexdigest()

st.title("🔐 Ransomware Integrity Checker — Web Simulation")
st.write("This demo simulates ransomware detection by comparing file integrity hashes safely online.")

st.header("Step 1 — Create Baseline")
baseline_files = st.file_uploader("Upload baseline files:", accept_multiple_files=True, key="base")

if st.button("Save Baseline") and baseline_files:
    baseline = {f.name: sha256_bytes(f.read()) for f in baseline_files}
    st.session_state["baseline"] = baseline
    st.success(f"Baseline saved with {len(baseline)} files.")
    st.json(baseline)

if "baseline" in st.session_state:
    st.info(f"Baseline loaded ({len(st.session_state['baseline'])} files).")

st.markdown("---")
st.header("Step 2 — Upload Current Files (to compare)")
current_files = st.file_uploader("Upload current files:", accept_multiple_files=True, key="current")

if st.button("Compare with Baseline") and current_files:
    if "baseline" not in st.session_state:
        st.error("No baseline found! Please create one first.")
    else:
        baseline = st.session_state["baseline"]
        current = {f.name: sha256_bytes(f.read()) for f in current_files}

        modified, new, deleted = [], [], []

        for name, old_hash in baseline.items():
            if name not in current:
                deleted.append(name)
            elif current[name] != old_hash:
                modified.append(name)
        for name in current:
            if name not in baseline:
                new.append(name)

        if not modified and not new and not deleted:
            st.success("✅ No suspicious changes detected.")
        else:
            st.warning("⚠ Possible ransomware-like activity detected:")
            if modified:
                st.error(f"Modified files: {modified}")
            if new:
                st.error(f"New files: {new}")
            if deleted:
                st.error(f"Deleted files: {deleted}")
