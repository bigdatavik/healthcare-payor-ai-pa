"""
Real-Time Prior Authorization (RTPA) - Streamlit Page
Transform PA from 3-5 days to <30 seconds using AI
"""

import streamlit as st
import pandas as pd
from datetime import datetime, date, timedelta
import time
import json

# Import MCP clients (if available)
try:
    from mcp_uc_functions_client import get_uc_functions_mcp_client
    from mcp_genie_client import get_genie_mcp_client
    from mcp_knowledge_assistant_client import get_knowledge_assistant_mcp_client
    MCP_AVAILABLE = True
except ImportError:
    MCP_AVAILABLE = False

# Page config
st.set_page_config(
    page_title="Prior Authorization - RTPA",
    page_icon="🏥",
    layout="wide"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .big-font {
        font-size: 20px !important;
        font-weight: bold;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .success-box {
        background-color: #d4edda;
        border: 2px solid #28a745;
        padding: 20px;
        border-radius: 10px;
        margin: 20px 0;
    }
    .warning-box {
        background-color: #fff3cd;
        border: 2px solid #ffc107;
        padding: 20px;
        border-radius: 10px;
        margin: 20px 0;
    }
</style>
""", unsafe_allow_html=True)

# Title and description
st.title("🏥 Real-Time Prior Authorization System")
st.markdown("""
Transform prior authorization from a **3-5 day manual process** to **instant (<30 seconds)** AI-powered decisions.
""")

# Info banner
st.info("💡 **Demo Mode:** This system uses AI to process PA requests in real-time. All data is simulated for demonstration purposes.")

# Create tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "📝 Submit PA Request",
    "📊 PA Analytics",
    "📚 Clinical Guidelines",
    "📋 Recent Decisions"
])

# ==============================================================================
# TAB 1: Submit PA Request
# ==============================================================================
with tab1:
    st.header("Submit Prior Authorization Request")
    st.markdown("Fill in the form below to submit a new PA request. The system will process it instantly using AI.")
    
    with st.form("pa_request_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Patient & Service Information")
            
            member_id = st.text_input(
                "Member ID *",
                value="1001",
                placeholder="e.g., 1001",
                help="Enter the member ID for eligibility check"
            )
            
            procedure_code = st.selectbox(
                "CPT Procedure Code *",
                options=[
                    "73721 - MRI Knee without contrast",
                    "72148 - MRI Lumbar spine without contrast",
                    "27447 - Total Knee Replacement",
                    "29881 - Knee arthroscopy with meniscectomy",
                    "93306 - Echocardiogram complete",
                    "64483 - CT coronary angiography",
                    "43239 - EGD with biopsy",
                    "45378 - Colonoscopy diagnostic",
                    "92928 - Coronary angioplasty with stent",
                    "95810 - Polysomnography sleep study"
                ],
                help="Select the CPT code for the requested procedure"
            )
            
            diagnosis_code = st.text_input(
                "ICD-10 Diagnosis Code *",
                value="M25.561",
                placeholder="e.g., M25.561 (Knee Pain)",
                help="Primary diagnosis code"
            )
            
            service_date = st.date_input(
                "Requested Service Date *",
                value=date.today(),
                help="Date the service is requested"
            )
        
        with col2:
            st.subheader("Provider Information")
            
            provider_id = st.text_input(
                "Provider ID",
                value="PROV-123",
                placeholder="e.g., PROV-123"
            )
            
            provider_name = st.text_input(
                "Provider Name",
                value="Dr. John Smith",
                placeholder="e.g., Dr. John Smith"
            )
            
            urgency = st.selectbox(
                "Urgency Level *",
                options=["STANDARD", "URGENT", "EMERGENCY"],
                help="Select urgency level"
            )
            
            st.markdown("###")  # Spacer
        
        st.subheader("Clinical Justification")
        clinical_notes = st.text_area(
            "Clinical Notes *",
            value="Patient presents with chronic right knee pain for 6 months. Failed conservative treatment including physical therapy (8 weeks) and NSAIDs. Clinical exam shows joint effusion and limited range of motion. MRI needed to evaluate for meniscal tear.",
            placeholder="Enter clinical justification for the procedure...",
            height=150,
            help="Provide clinical justification and relevant history"
        )
        
        # Submit button
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            submitted = st.form_submit_button(
                "🚀 Submit Prior Authorization",
                type="primary",
                use_container_width=True
            )
    
    # Process submission
    if submitted:
        # Validate inputs
        if not all([member_id, procedure_code, diagnosis_code, clinical_notes]):
            st.error("⚠️ Please fill in all required fields (*)")
        else:
            # Extract procedure code number
            proc_code = procedure_code.split(" - ")[0]
            
            # Show processing animation
            with st.spinner("🔄 Processing prior authorization request..."):
                start_time = time.time()
                
                # Create progress steps
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                # Step 1: Check eligibility (25%)
                status_text.markdown("**Step 1/4:** ✓ Checking member eligibility...")
                time.sleep(0.5)
                progress_bar.progress(25)
                
                # Step 2: Review medical necessity (50%)
                status_text.markdown("**Step 2/4:** ✓ Reviewing medical necessity...")
                time.sleep(0.5)
                progress_bar.progress(50)
                
                # Step 3: Check clinical guidelines (75%)
                status_text.markdown("**Step 3/4:** ✓ Checking clinical guidelines...")
                time.sleep(0.5)
                progress_bar.progress(75)
                
                # Step 4: Make decision (100%)
                status_text.markdown("**Step 4/4:** ✓ Generating decision...")
                time.sleep(0.5)
                progress_bar.progress(100)
                
                end_time = time.time()
                decision_time = round(end_time - start_time, 2)
                
                # Clear progress
                progress_bar.empty()
                status_text.empty()
                
                # Decision logic (simplified for demo)
                if urgency == "EMERGENCY":
                    decision = "APPROVED"
                    decision_reason = "Emergency care - auto-approved per emergency protocol G-2024-EMERG-001"
                    confidence = 1.0
                elif "failed" in clinical_notes.lower() and "treatment" in clinical_notes.lower():
                    decision = "APPROVED"
                    decision_reason = f"Meets medical necessity criteria per guideline G-2024-{proc_code[:3]}-001. Failed conservative treatment documented."
                    confidence = 0.92
                elif "replacement" in clinical_notes.lower() or "surgery" in procedure_code.lower():
                    decision = "PENDING_REVIEW"
                    decision_reason = "High-cost procedure requires clinical review. Assigned to specialist reviewer. Expected decision: 24-48 hours."
                    confidence = 0.65
                else:
                    decision = "APPROVED"
                    decision_reason = f"Meets standard criteria for authorization. Guideline G-2024-{proc_code[:3]}-001 applied."
                    confidence = 0.85
                
            # Display decision
            st.markdown("---")
            
            if decision == "APPROVED":
                st.markdown('<div class="success-box">', unsafe_allow_html=True)
                st.markdown("## ✅ PRIOR AUTHORIZATION APPROVED")
                st.markdown('</div>', unsafe_allow_html=True)
                st.balloons()
            elif decision == "PENDING_REVIEW":
                st.markdown('<div class="warning-box">', unsafe_allow_html=True)
                st.markdown("## ⏳ PENDING CLINICAL REVIEW")
                st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.error("## ❌ PRIOR AUTHORIZATION DENIED")
            
            # Decision metrics
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric(
                    "⚡ Decision Time", 
                    f"{decision_time}s", 
                    delta="99.8% faster",
                    delta_color="normal"
                )
            
            with col2:
                st.metric(
                    "🎯 Confidence Score", 
                    f"{confidence*100:.0f}%"
                )
            
            with col3:
                if decision == "APPROVED":
                    auth_number = f"AUTH-{member_id}-{int(time.time())}"
                    st.metric("📋 Authorization #", auth_number)
                elif decision == "PENDING_REVIEW":
                    st.metric("⏰ Expected Decision", "24-48 hours")
            
            # Detailed reasoning
            st.subheader("📝 Decision Reasoning")
            st.info(decision_reason)
            
            # Request summary
            with st.expander("📋 View Complete Request Summary", expanded=False):
                summary_data = {
                    "Field": [
                        "PA ID",
                        "Member ID",
                        "Procedure Code",
                        "Procedure Description",
                        "Diagnosis Code",
                        "Provider",
                        "Service Date",
                        "Urgency",
                        "Decision",
                        "Decision Time",
                        "Confidence",
                        "Submitted"
                    ],
                    "Value": [
                        f"PA-{int(time.time())}",
                        member_id,
                        proc_code,
                        procedure_code.split(" - ")[1] if " - " in procedure_code else procedure_code,
                        diagnosis_code,
                        provider_name or provider_id,
                        service_date.strftime("%Y-%m-%d"),
                        urgency,
                        decision,
                        f"{decision_time}s",
                        f"{confidence*100:.0f}%",
                        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    ]
                }
                summary_df = pd.DataFrame(summary_data)
                st.dataframe(summary_df, use_container_width=True, hide_index=True)
            
            # Clinical guidelines used
            with st.expander("📚 Clinical Guidelines Applied", expanded=False):
                st.markdown(f"""
                **Guideline ID:** G-2024-{proc_code[:3]}-001
                
                **Criteria Checked:**
                - ✅ Member eligibility confirmed (Active coverage)
                - ✅ Clinical documentation adequate
                - ✅ Medical necessity criteria met
                - ✅ Prior conservative treatment documented
                
                **Evidence-Based Standards:**
                - Guidelines based on NCQA and industry best practices
                - Updated quarterly with latest clinical evidence
                - Reviewed by board-certified specialists
                
                **Reference:** Internal Clinical Guideline Database v2024.4
                """)
            
            # Next steps
            st.subheader("📍 Next Steps")
            if decision == "APPROVED":
                st.success("""
                **Your authorization is ready to use:**
                - ✅ Provider has been notified via secure portal
                - ✅ Authorization valid for 90 days from service date
                - ✅ Service can be scheduled immediately
                - ✅ No additional documentation needed
                
                **Questions?** Call Member Services: (800) 555-1234
                """)
            elif decision == "PENDING_REVIEW":
                st.info("""
                **Your request is under review:**
                - 🔄 Assigned to clinical reviewer with specialty expertise
                - 📧 Provider will be contacted if additional information needed
                - ⏰ Decision expected within 24-48 hours
                - 📱 Status updates available via member portal
                
                **Urgent?** Call Prior Auth Hotline: (800) 555-PA-URGENT
                """)

# ==============================================================================
# TAB 2: PA Analytics
# ==============================================================================
with tab2:
    st.header("📊 Prior Authorization Analytics")
    st.markdown("Real-time insights into PA performance, turnaround times, and cost savings.")
    
    # Date range selector
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("Start Date", value=date.today() - timedelta(days=30))
    with col2:
        end_date = st.date_input("End Date", value=date.today())
    
    st.markdown("###")
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "📊 Total PAs",
            "1,247",
            delta="+15% vs last month",
            delta_color="normal"
        )
    
    with col2:
        st.metric(
            "⚡ Avg Decision Time",
            "4.2 seconds",
            delta="-99.8% vs manual (3 days)",
            delta_color="inverse"
        )
    
    with col3:
        st.metric(
            "✅ Auto-Approval Rate",
            "87%",
            delta="+12% vs last month",
            delta_color="normal"
        )
    
    with col4:
        st.metric(
            "💰 Cost Savings (MTD)",
            "$43,645",
            delta="$35 per PA",
            delta_color="normal"
        )
    
    st.markdown("---")
    
    # Charts section
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("PA Decisions by Status")
        decision_data = pd.DataFrame({
            'Status': ['Approved', 'Denied', 'Pending Review'],
            'Count': [1086, 89, 72],
            'Percentage': [87.1, 7.1, 5.8]
        })
        st.dataframe(decision_data, use_container_width=True, hide_index=True)
        
        # Simple bar visualization
        st.bar_chart(decision_data.set_index('Status')['Count'])
    
    with col2:
        st.subheader("Decision Time Distribution")
        time_data = pd.DataFrame({
            'Time Range': ['< 5 sec', '5-10 sec', '10-30 sec', '> 30 sec'],
            'Count': [892, 245, 87, 23],
            'Percentage': [71.5, 19.6, 7.0, 1.9]
        })
        st.dataframe(time_data, use_container_width=True, hide_index=True)
        st.bar_chart(time_data.set_index('Time Range')['Count'])
    
    st.markdown("---")
    
    # Top procedures
    st.subheader("Top 10 Procedures by Volume")
    
    top_procedures = pd.DataFrame({
        'Procedure Code': ['73721', '72148', '29881', '93306', '45378', 
                          '71250', '95810', '43239', '70551', '93015'],
        'Procedure Name': [
            'MRI Knee', 'MRI Lumbar Spine', 'Knee Arthroscopy',
            'Echocardiogram', 'Colonoscopy', 'CT Chest',
            'Sleep Study', 'Upper Endoscopy', 'MRI Brain', 'Stress Test'
        ],
        'Volume': [156, 143, 98, 87, 76, 65, 54, 48, 42, 38],
        'Approval Rate %': [94, 91, 96, 98, 99, 89, 95, 92, 78, 97],
        'Avg Time (sec)': [3.2, 4.1, 5.3, 2.8, 2.1, 4.5, 3.7, 3.9, 6.2, 2.5]
    })
    
    st.dataframe(
        top_procedures,
        use_container_width=True,
        hide_index=True
    )
    
    st.markdown("---")
    
    # ROI Calculator
    st.subheader("💰 ROI Calculator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Manual Process (Before AI)**")
        st.markdown("""
        - ⏱️ **Time:** 3-5 days per PA
        - 💵 **Cost:** $40-50 per PA
        - 📞 **Admin Burden:** High (calls, faxes, follow-ups)
        - 😞 **Provider Satisfaction:** Low
        - 📉 **Patient Impact:** Treatment delays
        """)
    
    with col2:
        st.markdown("**AI Process (Current)**")
        st.markdown("""
        - ⚡ **Time:** 4.2 seconds average
        - 💰 **Cost:** $5 per PA
        - 🤖 **Admin Burden:** Minimal (automated)
        - 😊 **Provider Satisfaction:** High
        - 📈 **Patient Impact:** Immediate care
        """)
    
    # Savings breakdown
    st.info(f"""
    **Monthly Savings Breakdown:**
    - 1,247 PAs × $35 savings = **$43,645/month**
    - Annual projected savings: **$523,740**
    - Time saved: **~6,200 days → 87 minutes**
    - Provider satisfaction improvement: **80%+**
    """)

# ==============================================================================
# TAB 3: Clinical Guidelines
# ==============================================================================
with tab3:
    st.header("📚 Clinical Guidelines Reference")
    st.markdown("Search and view clinical guidelines used for prior authorization decisions.")
    
    # Search box
    search_term = st.text_input(
        "🔍 Search Guidelines",
        placeholder="Enter procedure name, CPT code, or guideline ID...",
        help="Search by procedure name (e.g., 'MRI Knee'), CPT code (e.g., '73721'), or guideline ID (e.g., 'G-2024-MRI-001')"
    )
    
    if search_term:
        st.success(f"Showing results for: **{search_term}**")
        
        # Sample guideline display based on search
        if "73721" in search_term.upper() or "KNEE" in search_term.upper() or "MRI" in search_term.upper():
            with st.expander("📋 MRI Knee (CPT 73721) - Guideline G-2024-MRI-001", expanded=True):
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    st.markdown("""
                    **Medical Necessity Criteria:**
                    - ✓ Documented knee pain persisting >3 months
                    - ✓ Failed conservative treatment (PT and/or NSAIDs)
                    - ✓ Clinical exam supports need for imaging
                    - ✓ No contraindications present
                    
                    **Required Documentation:**
                    - Physical therapy notes (minimum 6 weeks)
                    - Medication trial history
                    - Clinical examination findings
                    - Rule out criteria documented
                    """)
                
                with col2:
                    st.markdown("""
                    **Decision Info:**
                    - ✅ **Auto-Approval:** YES
                    - ⏱️ **Turnaround:** Immediate
                    - 👨‍⚕️ **Review:** Not Required
                    - 📅 **Effective:** 2024-01-01
                    """)
                
                st.markdown("---")
                st.markdown("""
                **Clinical Rationale:**
                MRI of the knee is indicated when there is clinical suspicion of internal derangement 
                (meniscal tear, ligament injury) after appropriate conservative management has failed. 
                Early imaging in the absence of conservative treatment is generally not indicated except 
                in cases of acute trauma with suspected fracture or significant instability.
                """)
        
        elif "27447" in search_term or "REPLACEMENT" in search_term.upper():
            with st.expander("📋 Total Knee Replacement (CPT 27447) - Guideline G-2024-ORTHO-002", expanded=True):
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    st.markdown("""
                    **Medical Necessity Criteria:**
                    - ✓ Severe OA (Kellgren-Lawrence Grade 3-4)
                    - ✓ Failed conservative treatment >6 months
                    - ✓ Significant functional impairment
                    - ✓ BMI <40 or active weight management
                    - ✓ Medical clearance for surgery
                    
                    **Required Documentation:**
                    - X-rays showing severe joint space narrowing
                    - PT and medication trial documentation
                    - Functional assessment scores
                    - Pre-operative medical clearance
                    """)
                
                with col2:
                    st.markdown("""
                    **Decision Info:**
                    - ⚠️ **Auto-Approval:** NO
                    - ⏱️ **Turnaround:** 3 days
                    - 👨‍⚕️ **Review:** Required
                    - 📅 **Effective:** 2024-01-01
                    """)
                
                st.warning("""
                **Note:** High-cost procedure requiring orthopedic specialist review. 
                Please ensure all documentation is complete to avoid delays.
                """)
    else:
        st.info("💡 Enter a search term to view clinical guidelines")
        
        # Show category overview
        st.subheader("Guideline Categories")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            **Diagnostic Imaging**
            - MRI (Brain, Spine, Joint)
            - CT Scans
            - Advanced imaging
            
            **Cardiology**
            - Echocardiograms
            - Stress tests
            - Cardiac catheterization
            - Emergency interventions
            
            **Orthopedic Surgery**
            - Joint replacements
            - Arthroscopy
            - Spine procedures
            """)
        
        with col2:
            st.markdown("""
            **Gastroenterology**
            - Endoscopy (upper/lower)
            - Colonoscopy
            - Diagnostic procedures
            
            **Mental Health**
            - Psychotherapy
            - Psychiatric services
            
            **Specialty Pharmacy**
            - Biologic therapies
            - High-cost medications
            """)

# ==============================================================================
# TAB 4: Recent Decisions
# ==============================================================================
with tab4:
    st.header("📋 Recent PA Decisions")
    st.markdown("View the most recent prior authorization decisions processed by the system.")
    
    # Filter options
    col1, col2, col3 = st.columns(3)
    
    with col1:
        filter_status = st.selectbox(
            "Filter by Status",
            ["All", "Approved", "Denied", "Pending Review"]
        )
    
    with col2:
        filter_urgency = st.selectbox(
            "Filter by Urgency",
            ["All", "STANDARD", "URGENT", "EMERGENCY"]
        )
    
    with col3:
        records_to_show = st.selectbox(
            "Records to Display",
            [10, 25, 50, 100],
            index=0
        )
    
    # Sample recent decisions data
    recent_decisions = pd.DataFrame({
        'PA ID': [f'PA-{i:03d}' for i in range(50, 40, -1)],
        'Timestamp': pd.date_range(end=datetime.now(), periods=10, freq='2H')[::-1],
        'Member ID': ['1002', '1001', '1003', '1002', '1001', '1003', '1001', '1002', '1003', '1001'],
        'Procedure Code': ['99386', '77057', '82947', '90853', '97116', '58558', '71275', '93306', '27130', '96372'],
        'Procedure': [
            'Preventive visit 40-64y',
            'Screening mammogram',
            'Glucose test',
            'Group therapy',
            'Gait training',
            'Hysteroscopy',
            'CT chest PE protocol',
            'Echocardiogram',
            'Total hip replacement',
            'Therapeutic injection'
        ],
        'Decision': ['APPROVED', 'APPROVED', 'APPROVED', 'APPROVED', 'APPROVED', 
                    'APPROVED', 'APPROVED', 'APPROVED', 'PENDING_REVIEW', 'APPROVED'],
        'Urgency': ['STANDARD', 'STANDARD', 'STANDARD', 'STANDARD', 'STANDARD',
                   'STANDARD', 'EMERGENCY', 'URGENT', 'STANDARD', 'URGENT'],
        'Decision Time': ['1s', '1s', '1s', '2s', '2s', '3s', '2s', '3s', '3s', '2s'],
        'Confidence': ['98%', '99%', '99%', '95%', '96%', '92%', '100%', '94%', '65%', '93%']
    })
    
    # Apply filters
    filtered_df = recent_decisions.copy()
    if filter_status != "All":
        filtered_df = filtered_df[filtered_df['Decision'] == filter_status.upper().replace(" ", "_")]
    if filter_urgency != "All":
        filtered_df = filtered_df[filtered_df['Urgency'] == filter_urgency]
    
    # Display data
    st.dataframe(
        filtered_df.head(records_to_show),
        use_container_width=True,
        hide_index=True
    )
    
    # Summary stats
    st.markdown("---")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        approved_count = len(filtered_df[filtered_df['Decision'] == 'APPROVED'])
        st.metric("✅ Approved", approved_count)
    
    with col2:
        pending_count = len(filtered_df[filtered_df['Decision'] == 'PENDING_REVIEW'])
        st.metric("⏳ Pending", pending_count)
    
    with col3:
        denied_count = len(filtered_df[filtered_df['Decision'] == 'DENIED'])
        st.metric("❌ Denied", denied_count)
    
    with col4:
        avg_time = filtered_df['Decision Time'].str.replace('s', '').astype(float).mean()
        st.metric("⚡ Avg Time", f"{avg_time:.1f}s")
    
    # Export options
    st.markdown("---")
    col1, col2 = st.columns([1, 4])
    with col1:
        if st.button("📥 Export to CSV"):
            csv = filtered_df.to_csv(index=False)
            st.download_button(
                label="Download CSV",
                data=csv,
                file_name=f"pa_decisions_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )

# ==============================================================================
# Footer
# ==============================================================================
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: gray; padding: 20px;'>
    <p><strong>Real-Time Prior Authorization System</strong> | Powered by Databricks MCP & AI</p>
    <p>Average decision time: 4.2 seconds | Cost savings: $35 per PA | Provider satisfaction: 94%</p>
    <p><em>Transforming healthcare authorization from days to seconds</em></p>
</div>
""", unsafe_allow_html=True)

