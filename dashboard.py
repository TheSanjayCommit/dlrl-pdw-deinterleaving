# import streamlit as st
# from firebase_config import db

# def show_dashboard(uid):
#     user = db.collection("users").document(uid).get().to_dict()

#     st.success("Authenticated Successfully")
#     st.write("### User Dashboard")
#     st.write(f"**Name:** {user['name']}")
#     st.write(f"**Email:** {user['email']}")
#     st.write(f"**Role:** {user['role']}")

#     if st.button("Logout"):
#         st.session_state.clear()
#         st.rerun()











import streamlit as st

def show_dashboard(uid=None):
    st.title("📡 Radar PDW De-Interleaving Application")

    # ---------------- PROJECT STATUS & CREDITS ----------------
    st.markdown("### 📌 Project Status")
    st.info(
        """
        **This project is under development**  
        **Under the guidance of:** Sunil Kumar Sir, Sc ‘F’  

        **Done by:**  
        • Sanjay Nalamasa  
        • Krithika Palladhi
        """
    )

    st.divider()

    # ---------------- PROJECT OVERVIEW ----------------
    st.markdown("### 🧠 Project Overview")
    st.write(
        """
        This project simulates the working of a real **Electronic Warfare (EW) system**.
        In practical scenarios, an **ESM receiver** intercepts radar pulses transmitted by
        multiple radar emitters. These pulses get **interleaved**, and the system must
        automatically **separate (de-interleave)** them.

        Since real **PDW (Pulse Descriptor Word)** data cannot be shared, this application
        simulates a radar environment and generates realistic PDW data before applying
        de-interleaving algorithms.
        """
    )

    st.divider()

    # ---------------- APPLICATION FLOW ----------------
    st.markdown("### 🔄 Overall Application Flow")
    st.code(
        """
        Login
          ↓
        Simulation Phase (PDW Generation)
          ↓
        De-Interleaving Phase (Apply Algorithm)
          ↓
        Results
        """
    )

    st.divider()

    # ---------------- SIMULATION PHASE ----------------
    st.markdown("### 🧪 Simulation Phase – PDW Generation")
    st.write(
        """
        The simulation phase replaces real radar hardware.  
        Users define how radars behave, and the system generates corresponding PDWs.

        **Key Inputs:**
        - Simulation Time
        - Number of Emitters
        - Number of Modes
        - Radar / Modulation Type (Pulsed Radar)
        - Frequency Type (Fixed / Agile)
        - PRI Type (Fixed / Jittered)
        """
    )

    st.markdown("**Parameter Ranges:**")
    st.write(
        """
        - Frequency (min & max)
        - PRI (min & max)
        - Pulse Width (min & max)
        - Amplitude (min & max)
        - DOA (min & max)
        """
    )

    st.markdown("**ESM Capabilities:**")
    st.write(
        """
        - TOA Resolution  
        - Frequency Resolution  
        - Minimum Detectable Amplitude  
        """
    )

    st.write(
        """
        When the user clicks **Generate**, the system:
        1. Reads all inputs  
        2. Generates pulse trains per emitter  
        3. Applies ESM effects  
        4. Produces interleaved PDW data  
        5. Sends PDWs to the next phase  
        """
    )

    st.divider()

    # ---------------- DE-INTERLEAVING PHASE ----------------
    st.markdown("### 🧩 De-Interleaving Phase")
    st.write(
        """
        In this phase, **unsupervised clustering algorithms** are applied
        to separate interleaved PDWs into emitter-wise clusters.

        **Process Includes:**
        - Feature selection
        - Normalization
        - Clustering using:
          - DBSCAN
          - HDBSCAN
        """
    )

    st.divider()

    # ---------------- OUTPUT SECTION ----------------
    st.markdown("### 📤 Output")
    st.write(
        """
        - Clustered PDWs  
        - Each cluster corresponds to one radar emitter  
        - Emitter-wise separation  
        - CSV export / visualization (future extension)  
        """
    )

    st.divider()

    # ---------------- ONE-LINE SUMMARY ----------------
    st.markdown("### 📝 One-Line Summary")
    st.success(
        "The application allows a user to simulate a radar environment, generate realistic "
        "interleaved PDW data, and automatically de-interleave it into individual emitters "
        "using an unsupervised clustering algorithm."
    )

    st.divider()

    # ---------------- LOGOUT ----------------
    if st.button("🔒 Logout"):
        st.session_state.clear()
        st.rerun()
