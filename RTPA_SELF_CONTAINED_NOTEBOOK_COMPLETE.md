# RTPA Self-Contained Notebook - Complete Code

**Copy-paste this entire notebook into Databricks**

This notebook generates ALL data inline - no CSV uploads needed!

---

## Cell 0: Title (Markdown)

```markdown
# Real-Time Prior Authorization (RTPA) - Self-Contained Setup
This notebook creates a complete, self-contained RTPA demo environment.

**What we'll create:**
1. Catalog and Schema (if not exists)
2. 5 UC Tables with inline-generated sample data (no file uploads needed!)
   - `pa_members` (30 members)
   - `pa_providers` (20 providers)
   - `prior_authorizations` (50 PA records)
   - `clinical_guidelines` (20 guidelines)
   - `pa_decision_log` (audit log)
3. 5 UC Functions for PA processing
4. Test queries to verify everything works

**Total time:** 5-10 minutes  
**No external files required!** ✅
```

---

## Cell 1: Configuration (Python)

```python
# Configuration
CATALOG = "my_catalog"
SCHEMA = "payor_pa"  # Separate schema for self-contained PA demo

# Create catalog if not exists
spark.sql(f"CREATE CATALOG IF NOT EXISTS {CATALOG}")
print(f"✅ Catalog: {CATALOG}")

# Create schema if not exists
spark.sql(f"CREATE SCHEMA IF NOT EXISTS {CATALOG}.{SCHEMA}")
print(f"✅ Schema: {SCHEMA}")

# Use the schema
spark.sql(f"USE CATALOG {CATALOG}")
spark.sql(f"USE SCHEMA {SCHEMA}")

print(f"\n🎯 Working in: {CATALOG}.{SCHEMA}")
print(f"📦 Self-contained PA demo - no external files needed!")
```

---

## Cell 2: Drop Existing Tables (Python)

```python
# Drop existing tables if they exist (for clean re-runs)
tables_to_drop = [
    "pa_members",
    "pa_providers", 
    "prior_authorizations",
    "clinical_guidelines",
    "pa_decision_log"
]

for table in tables_to_drop:
    spark.sql(f"DROP TABLE IF EXISTS {CATALOG}.{SCHEMA}.{table}")
    print(f"  Dropped {table} (if existed)")

print("\n✅ Ready for fresh setup!")
```

---

## Cell 3: Create pa_members Table (Python)

```python
# Create pa_members table with inline data
from datetime import date

# Define schema
spark.sql(f"""
CREATE TABLE {CATALOG}.{SCHEMA}.pa_members (
    member_id STRING NOT NULL,
    first_name STRING,
    last_name STRING,
    date_of_birth DATE,
    plan_id STRING,
    plan_status STRING,
    plan_effective_date DATE,
    plan_termination_date DATE
)
COMMENT 'Member data for PA demo'
""")

# Generate 30 sample members inline
members_data = [
    ("1001", "John", "Doe", date(1985, 3, 15), "PPO-001", "ACTIVE", date(2024, 1, 1), None),
    ("1002", "Jane", "Smith", date(1990, 7, 22), "HMO-001", "ACTIVE", date(2024, 1, 1), None),
    ("1003", "Robert", "Johnson", date(1978, 11, 8), "PPO-002", "ACTIVE", date(2024, 1, 1), None),
    ("1004", "Maria", "Garcia", date(1982, 5, 30), "PPO-001", "ACTIVE", date(2024, 1, 1), None),
    ("1005", "Michael", "Brown", date(1975, 9, 12), "HMO-002", "ACTIVE", date(2024, 1, 1), None),
    ("1006", "Linda", "Davis", date(1988, 2, 18), "PPO-003", "ACTIVE", date(2024, 1, 1), None),
    ("1007", "William", "Miller", date(1992, 6, 25), "PPO-001", "ACTIVE", date(2024, 1, 1), None),
    ("1008", "Patricia", "Wilson", date(1980, 12, 3), "HMO-001", "ACTIVE", date(2024, 1, 1), None),
    ("1009", "James", "Moore", date(1987, 4, 14), "PPO-002", "ACTIVE", date(2024, 1, 1), None),
    ("1010", "Jennifer", "Taylor", date(1995, 8, 7), "PPO-001", "ACTIVE", date(2024, 1, 1), None),
    ("1011", "David", "Anderson", date(1983, 10, 20), "HMO-002", "ACTIVE", date(2024, 1, 1), None),
    ("1012", "Mary", "Thomas", date(1991, 1, 16), "PPO-003", "ACTIVE", date(2024, 1, 1), None),
    ("1013", "Richard", "Jackson", date(1977, 7, 9), "PPO-001", "ACTIVE", date(2024, 1, 1), None),
    ("1014", "Susan", "White", date(1989, 3, 28), "HMO-001", "ACTIVE", date(2024, 1, 1), None),
    ("1015", "Joseph", "Harris", date(1984, 11, 5), "PPO-002", "ACTIVE", date(2024, 1, 1), None),
    ("1016", "Lisa", "Martin", date(1993, 5, 19), "PPO-001", "ACTIVE", date(2024, 1, 1), None),
    ("1017", "Thomas", "Thompson", date(1981, 9, 11), "HMO-002", "ACTIVE", date(2024, 1, 1), None),
    ("1018", "Nancy", "Garcia", date(1986, 2, 24), "PPO-003", "ACTIVE", date(2024, 1, 1), None),
    ("1019", "Charles", "Martinez", date(1994, 6, 13), "PPO-001", "ACTIVE", date(2024, 1, 1), None),
    ("1020", "Karen", "Robinson", date(1979, 12, 1), "HMO-001", "ACTIVE", date(2024, 1, 1), None),
    ("1021", "Daniel", "Clark", date(1988, 4, 17), "PPO-002", "ACTIVE", date(2024, 1, 1), None),
    ("1022", "Betty", "Rodriguez", date(1992, 8, 6), "PPO-001", "ACTIVE", date(2024, 1, 1), None),
    ("1023", "Matthew", "Lewis", date(1976, 10, 29), "HMO-002", "ACTIVE", date(2024, 1, 1), None),
    ("1024", "Sandra", "Lee", date(1990, 1, 22), "PPO-003", "ACTIVE", date(2024, 1, 1), None),
    ("1025", "Donald", "Walker", date(1985, 7, 15), "PPO-001", "ACTIVE", date(2024, 1, 1), None),
    ("1026", "Ashley", "Hall", date(1991, 3, 8), "HMO-001", "ACTIVE", date(2024, 1, 1), None),
    ("1027", "Steven", "Allen", date(1982, 11, 26), "PPO-002", "ACTIVE", date(2024, 1, 1), None),
    ("1028", "Donna", "Young", date(1987, 5, 4), "PPO-001", "ACTIVE", date(2024, 1, 1), None),
    ("1029", "Paul", "Hernandez", date(1993, 9, 18), "HMO-002", "ACTIVE", date(2024, 1, 1), None),
    ("1030", "Carol", "King", date(1980, 2, 10), "PPO-003", "ACTIVE", date(2024, 1, 1), None),
]

members_df = spark.createDataFrame(members_data, 
    ["member_id", "first_name", "last_name", "date_of_birth", "plan_id", "plan_status", "plan_effective_date", "plan_termination_date"])

members_df.write.mode("append").saveAsTable(f"{CATALOG}.{SCHEMA}.pa_members")

print(f"✅ pa_members table created with {members_df.count()} members")
```

---

## Cell 4: Create pa_providers Table (Python)

```python
# Create pa_providers table with inline data

spark.sql(f"""
CREATE TABLE {CATALOG}.{SCHEMA}.pa_providers (
    provider_id STRING NOT NULL,
    provider_name STRING,
    specialty STRING,
    network_status STRING,
    npi STRING
)
COMMENT 'Provider data for PA demo'
""")

# Generate 20 sample providers inline
providers_data = [
    ("PROV-123", "Dr. John Smith", "Orthopedic Surgery", "IN_NETWORK", "1234567890"),
    ("PROV-124", "Dr. Sarah Johnson", "Orthopedic Surgery", "IN_NETWORK", "1234567891"),
    ("PROV-125", "Dr. Robert Lee", "Cardiology", "IN_NETWORK", "1234567892"),
    ("PROV-126", "Dr. Lisa Chen", "Neurology", "IN_NETWORK", "1234567893"),
    ("PROV-127", "Dr. James Wilson", "Wound Care", "IN_NETWORK", "1234567894"),
    ("PROV-128", "Dr. Mary Brown", "Cardiology", "IN_NETWORK", "1234567895"),
    ("PROV-129", "Dr. David Kim", "Radiology", "IN_NETWORK", "1234567896"),
    ("PROV-130", "Dr. Jennifer Park", "Radiology", "IN_NETWORK", "1234567897"),
    ("PROV-131", "Dr. Michael Davis", "Gastroenterology", "IN_NETWORK", "1234567898"),
    ("PROV-132", "Dr. Emily White", "Psychiatry", "IN_NETWORK", "1234567899"),
    ("PROV-133", "Dr. Christopher Moore", "Physical Medicine", "IN_NETWORK", "1234567800"),
    ("PROV-134", "Dr. Amanda Taylor", "Oncology", "IN_NETWORK", "1234567801"),
    ("PROV-135", "Dr. Daniel Martinez", "Pulmonology", "IN_NETWORK", "1234567802"),
    ("PROV-136", "Dr. Jessica Anderson", "Rheumatology", "IN_NETWORK", "1234567803"),
    ("PROV-137", "Dr. Ryan Thomas", "Neurosurgery", "IN_NETWORK", "1234567804"),
    ("PROV-138", "Dr. Laura Jackson", "Endocrinology", "IN_NETWORK", "1234567805"),
    ("PROV-139", "Dr. Kevin Harris", "Urology", "IN_NETWORK", "1234567806"),
    ("PROV-140", "Dr. Michelle Clark", "Dermatology", "IN_NETWORK", "1234567807"),
    ("PROV-141", "Dr. Brian Lewis", "Ophthalmology", "IN_NETWORK", "1234567808"),
    ("PROV-142", "Dr. Nicole Walker", "Pain Management", "IN_NETWORK", "1234567809"),
]

providers_df = spark.createDataFrame(providers_data,
    ["provider_id", "provider_name", "specialty", "network_status", "npi"])

providers_df.write.mode("append").saveAsTable(f"{CATALOG}.{SCHEMA}.pa_providers")

print(f"✅ pa_providers table created with {providers_df.count()} providers")
```

---

## Cell 5: Create prior_authorizations Table (Python)

```python
# Create prior_authorizations table with inline data

spark.sql(f"""
CREATE TABLE {CATALOG}.{SCHEMA}.prior_authorizations (
    pa_id STRING NOT NULL,
    member_id STRING NOT NULL,
    provider_id STRING,
    provider_name STRING,
    procedure_code STRING NOT NULL,
    procedure_description STRING,
    diagnosis_codes STRING,
    clinical_notes STRING,
    requested_date DATE,
    decision STRING,
    decision_reason STRING,
    urgency STRING,
    decision_time_seconds INT,
    status STRING
)
COMMENT 'Prior authorization requests and decisions'
""")

# Generate 50 sample PA records inline
pa_data = [
    ("PA-001", "1001", "PROV-123", "Dr. John Smith", "73721", "MRI Knee without contrast", '["M25.561"]', "Chronic right knee pain for 6 months. Failed conservative treatment with PT and NSAIDs.", date(2024, 10, 5), "APPROVE", "Meets medical necessity criteria. Failed conservative treatment documented.", "STANDARD", 4, "APPROVED"),
    ("PA-002", "1002", "PROV-124", "Dr. Sarah Johnson", "27447", "Total Knee Replacement", '["M17.11"]', "Severe right knee OA with bone-on-bone contact. Failed conservative management >12 months.", date(2024, 10, 5), "PENDING_REVIEW", "High-cost procedure requires clinical review per policy.", "STANDARD", 3, "REVIEW_REQUIRED"),
    ("PA-003", "1003", "PROV-125", "Dr. Robert Lee", "92928", "Coronary angioplasty with stent", '["I25.10"]', "Unstable angina with 90% LAD stenosis on cardiac cath. STEMI protocol activated.", date(2024, 10, 5), "APPROVE", "Emergency cardiac intervention. Auto-approved per critical care protocol.", "EMERGENCY", 2, "APPROVED"),
    ("PA-004", "1004", "PROV-126", "Dr. Lisa Chen", "70551", "MRI Brain without contrast", '["G43.909"]', "Chronic migraines with recent change in pattern. Neurologic exam shows subtle abnormalities.", date(2024, 10, 6), "PENDING_REVIEW", "Clinical review recommended. Need to verify failed prophylactic treatment.", "URGENT", 2, "REVIEW_REQUIRED"),
    ("PA-005", "1005", "PROV-127", "Dr. James Wilson", "11042", "Debridement diabetic foot ulcer", '["E11.621","L97.519"]', "Type 2 diabetes with right foot ulcer. Wound 3x2cm with exposed tendon.", date(2024, 10, 7), "APPROVE", "Medically necessary wound care for diabetic complication.", "URGENT", 3, "APPROVED"),
    ("PA-006", "1006", "PROV-128", "Dr. Mary Brown", "93306", "Echocardiogram complete", '["I11.0"]', "Hypertensive heart disease. New onset SOB and peripheral edema. Elevated BNP.", date(2024, 10, 8), "APPROVE", "Appropriate diagnostic imaging for new cardiac symptoms.", "STANDARD", 4, "APPROVED"),
    ("PA-007", "1007", "PROV-129", "Dr. David Kim", "64483", "CT coronary angiography", '["I25.10"]', "Atypical chest pain. Intermediate pretest probability for CAD. Abnormal EKG.", date(2024, 10, 9), "APPROVE", "Appropriate initial cardiac imaging per chest pain protocol.", "URGENT", 3, "APPROVED"),
    ("PA-008", "1008", "PROV-130", "Dr. Jennifer Park", "77065", "Diagnostic mammogram bilateral", '["N60.01"]', "Palpable left breast mass. No prior mammogram on file. Age 45.", date(2024, 10, 10), "APPROVE", "Diagnostic mammogram for palpable mass. Meets screening criteria.", "URGENT", 2, "APPROVED"),
    ("PA-009", "1009", "PROV-131", "Dr. Michael Davis", "43239", "Upper endoscopy with biopsy", '["K21.9"]', "GERD refractory to PPI therapy. Alarm symptoms present. R/O Barrett's esophagus.", date(2024, 10, 11), "APPROVE", "Appropriate diagnostic procedure for refractory GERD with alarm symptoms.", "STANDARD", 5, "APPROVED"),
    ("PA-010", "1010", "PROV-132", "Dr. Emily White", "90837", "Psychotherapy 60 minutes", '["F32.1"]', "Major depressive disorder, moderate. Failed initial SSRI trial. Suicidal ideation present.", date(2024, 10, 12), "APPROVE", "Mental health services approved. Meets medical necessity for intensive therapy.", "URGENT", 2, "APPROVED"),
    ("PA-011", "1011", "PROV-123", "Dr. John Smith", "29881", "Knee arthroscopy with meniscectomy", '["M23.201"]', "MRI-confirmed medial meniscus tear. Mechanical symptoms with locking.", date(2024, 10, 13), "APPROVE", "MRI-confirmed diagnosis with mechanical symptoms. Meets surgical criteria.", "STANDARD", 4, "APPROVED"),
    ("PA-012", "1012", "PROV-133", "Dr. Christopher Moore", "97110", "Therapeutic exercise", '["M54.5"]', "Low back pain with radiculopathy. Post-laminectomy rehabilitation.", date(2024, 10, 14), "APPROVE", "Post-surgical rehabilitation. 12 visits approved.", "STANDARD", 3, "APPROVED"),
    ("PA-013", "1013", "PROV-134", "Dr. Amanda Taylor", "96413", "Chemotherapy administration IV", '["C50.911"]', "Stage II breast cancer. Adjuvant chemotherapy per oncology guidelines.", date(2024, 10, 15), "APPROVE", "Medically necessary cancer treatment. Meets NCCN guidelines.", "STANDARD", 5, "APPROVED"),
    ("PA-014", "1014", "PROV-135", "Dr. Daniel Martinez", "94729", "Pulmonary function test", '["J44.1"]', "COPD with acute exacerbation. Baseline PFTs needed for management.", date(2024, 10, 16), "APPROVE", "Appropriate diagnostic test for COPD management.", "STANDARD", 3, "APPROVED"),
    ("PA-015", "1015", "PROV-136", "Dr. Jessica Anderson", "20610", "Joint injection major joint", '["M19.071"]', "Right knee OA. Failed oral NSAIDs. Candidate for intra-articular steroid.", date(2024, 10, 17), "APPROVE", "Conservative treatment for OA. Failed oral therapy documented.", "STANDARD", 4, "APPROVED"),
    ("PA-016", "1016", "PROV-137", "Dr. Ryan Thomas", "63030", "Lumbar laminectomy", '["M51.16"]', "L4-L5 disc herniation with cauda equina syndrome. Progressive neurologic deficit.", date(2024, 10, 18), "APPROVE", "Emergency neurosurgical intervention for cauda equina syndrome.", "EMERGENCY", 1, "APPROVED"),
    ("PA-017", "1017", "PROV-138", "Dr. Laura Jackson", "78306", "Bone density study", '["M81.0"]', "Age-appropriate osteoporosis screening. Post-menopausal female age 65.", date(2024, 10, 19), "APPROVE", "Preventive care. Meets USPSTF screening guidelines.", "STANDARD", 2, "APPROVED"),
    ("PA-018", "1018", "PROV-139", "Dr. Kevin Harris", "52000", "Cystoscopy", '["N30.90"]', "Recurrent UTIs. Hematuria. R/O bladder pathology.", date(2024, 10, 20), "APPROVE", "Appropriate diagnostic procedure for recurrent UTIs with hematuria.", "STANDARD", 4, "APPROVED"),
    ("PA-019", "1019", "PROV-140", "Dr. Michelle Clark", "17311", "Mohs surgery", '["C44.319"]', "Basal cell carcinoma right cheek. High-risk location.", date(2024, 10, 21), "APPROVE", "Appropriate treatment for high-risk skin cancer. Meets NCCN criteria.", "STANDARD", 5, "APPROVED"),
    ("PA-020", "1020", "PROV-141", "Dr. Brian Lewis", "66984", "Cataract surgery with IOL", '["H25.11"]', "Right eye cataract. Visual acuity 20/50. Affecting ADLs.", date(2024, 10, 22), "APPROVE", "Meets visual acuity criteria for cataract surgery.", "STANDARD", 3, "APPROVED"),
    ("PA-021", "1021", "PROV-142", "Dr. Nicole Walker", "64483", "Lumbar epidural injection", '["M54.16"]', "Chronic low back pain with radiculopathy. Failed conservative treatment.", date(2024, 10, 23), "APPROVE", "Pain management intervention. Failed PT and oral medications.", "STANDARD", 4, "APPROVED"),
    ("PA-022", "1022", "PROV-123", "Dr. John Smith", "27130", "Total hip replacement", '["M16.11"]', "Severe right hip OA. Failed conservative treatment. Significantly affecting mobility.", date(2024, 10, 24), "PENDING_REVIEW", "High-cost orthopedic procedure. Clinical review assigned.", "STANDARD", 3, "REVIEW_REQUIRED"),
    ("PA-023", "1023", "PROV-125", "Dr. Robert Lee", "33533", "Coronary artery bypass graft", '["I25.10"]', "Triple vessel CAD. Left main disease. Not candidate for PCI.", date(2024, 10, 25), "APPROVE", "Medically necessary cardiac surgery. Meets ACC/AHA guidelines.", "URGENT", 2, "APPROVED"),
    ("PA-024", "1024", "PROV-126", "Dr. Lisa Chen", "95116", "EEG with video", '["G40.909"]', "New onset seizures. Need to characterize seizure type for treatment.", date(2024, 10, 26), "APPROVE", "Appropriate diagnostic test for new onset seizures.", "URGENT", 3, "APPROVED"),
    ("PA-025", "1025", "PROV-131", "Dr. Michael Davis", "45378", "Colonoscopy diagnostic", '["K62.5"]', "Rectal bleeding. Change in bowel habits. Family history of colon cancer.", date(2024, 10, 27), "APPROVE", "Appropriate screening. Alarm symptoms and family history present.", "STANDARD", 4, "APPROVED"),
    ("PA-026", "1026", "PROV-134", "Dr. Amanda Taylor", "77427", "Radiation treatment management", '["C61"]', "Prostate cancer. Definitive radiation therapy per NCCN guidelines.", date(2024, 10, 28), "APPROVE", "Medically necessary cancer treatment. Meets evidence-based criteria.", "STANDARD", 5, "APPROVED"),
    ("PA-027", "1027", "PROV-135", "Dr. Daniel Martinez", "31622", "Bronchoscopy with biopsy", '["R91.1"]', "Solitary pulmonary nodule. PET-positive. High suspicion for malignancy.", date(2024, 10, 29), "APPROVE", "Appropriate diagnostic procedure for suspicious lung lesion.", "URGENT", 3, "APPROVED"),
    ("PA-028", "1028", "PROV-137", "Dr. Ryan Thomas", "22630", "Lumbar fusion", '["M43.16"]', "Grade 2 spondylolisthesis L4-L5. Failed conservative treatment >6 months.", date(2024, 10, 30), "PENDING_REVIEW", "Complex spinal surgery. Requires neurosurgery peer review.", "STANDARD", 3, "REVIEW_REQUIRED"),
    ("PA-029", "1029", "PROV-138", "Dr. Laura Jackson", "82962", "Glucose monitoring continuous", '["E10.65"]', "Type 1 diabetes with poor control. Multiple hypoglycemic episodes.", date(2024, 10, 31), "APPROVE", "DME for diabetes management. Meets criteria for CGM.", "STANDARD", 4, "APPROVED"),
    ("PA-030", "1030", "PROV-139", "Dr. Kevin Harris", "55866", "Laparoscopic prostatectomy", '["C61"]', "Localized prostate cancer. Gleason 7. Candidate for surgical treatment.", date(2024, 11, 1), "APPROVE", "Appropriate cancer treatment. Meets NCCN surgical criteria.", "STANDARD", 5, "APPROVED"),
    ("PA-031", "1001", "PROV-128", "Dr. Mary Brown", "93000", "Electrocardiogram", '["I10"]', "Hypertension. Baseline EKG for cardiovascular risk assessment.", date(2024, 11, 2), "APPROVE", "Appropriate cardiovascular screening.", "STANDARD", 2, "APPROVED"),
    ("PA-032", "1002", "PROV-133", "Dr. Christopher Moore", "97140", "Manual therapy", '["M25.561"]', "Right knee pain. Adjunct to therapeutic exercise program.", date(2024, 11, 3), "APPROVE", "Appropriate adjunct therapy. 8 visits approved.", "STANDARD", 3, "APPROVED"),
    ("PA-033", "1003", "PROV-140", "Dr. Michelle Clark", "11100", "Skin biopsy", '["L98.9"]', "Suspicious skin lesion right arm. R/O melanoma.", date(2024, 11, 4), "APPROVE", "Appropriate diagnostic procedure for suspicious lesion.", "STANDARD", 3, "APPROVED"),
    ("PA-034", "1004", "PROV-141", "Dr. Brian Lewis", "92134", "Optical coherence tomography", '["H35.31"]', "Age-related macular degeneration. Monitoring for disease progression.", date(2024, 11, 5), "APPROVE", "Appropriate monitoring for AMD. Meets ophthalmology guidelines.", "STANDARD", 3, "APPROVED"),
    ("PA-035", "1005", "PROV-142", "Dr. Nicole Walker", "62311", "Lumbar facet joint injection", '["M47.816"]', "Lumbar facet arthropathy. Failed conservative treatment.", date(2024, 11, 6), "APPROVE", "Pain management intervention. Conservative treatment failed.", "STANDARD", 4, "APPROVED"),
    ("PA-036", "1006", "PROV-123", "Dr. John Smith", "29827", "Shoulder arthroscopy", '["M75.100"]', "Rotator cuff tear. Failed conservative treatment 3 months.", date(2024, 11, 7), "APPROVE", "MRI-confirmed rotator cuff tear. Conservative treatment failed.", "STANDARD", 4, "APPROVED"),
    ("PA-037", "1007", "PROV-125", "Dr. Robert Lee", "93458", "Cardiac catheterization", '["I20.0"]', "Unstable angina. Positive stress test. High-risk features.", date(2024, 11, 8), "APPROVE", "Appropriate cardiac diagnostic procedure. High-risk presentation.", "URGENT", 2, "APPROVED"),
    ("PA-038", "1008", "PROV-130", "Dr. Jennifer Park", "74177", "CT abdomen and pelvis with contrast", '["R10.9"]', "Acute abdominal pain. Elevated WBC. R/O appendicitis.", date(2024, 11, 9), "APPROVE", "Appropriate emergency imaging for acute abdomen.", "EMERGENCY", 1, "APPROVED"),
    ("PA-039", "1009", "PROV-132", "Dr. Emily White", "90834", "Psychotherapy 45 minutes", '["F41.1"]', "Generalized anxiety disorder. Failed initial medication trial.", date(2024, 11, 10), "APPROVE", "Mental health services. 12 sessions approved.", "STANDARD", 3, "APPROVED"),
    ("PA-040", "1010", "PROV-136", "Dr. Jessica Anderson", "20605", "Intermediate joint injection", '["M79.641"]', "Right shoulder pain. Subacromial bursitis. Failed oral NSAIDs.", date(2024, 11, 11), "APPROVE", "Conservative treatment for bursitis. Failed oral therapy.", "STANDARD", 3, "APPROVED"),
    ("PA-041", "1011", "PROV-129", "Dr. David Kim", "72148", "MRI lumbar spine without contrast", '["M54.16"]', "Low back pain with radiculopathy >6 weeks. Positive straight leg raise.", date(2024, 11, 12), "APPROVE", "Appropriate imaging for radiculopathy. Meets clinical criteria.", "STANDARD", 4, "APPROVED"),
    ("PA-042", "1012", "PROV-131", "Dr. Michael Davis", "43235", "Upper endoscopy diagnostic", '["K25.9"]', "Peptic ulcer disease. H. pylori positive. Post-treatment surveillance.", date(2024, 11, 13), "APPROVE", "Appropriate surveillance endoscopy for PUD.", "STANDARD", 4, "APPROVED"),
    ("PA-043", "1013", "PROV-134", "Dr. Amanda Taylor", "38220", "Bone marrow biopsy", '["D64.9"]', "Unexplained anemia. Pancytopenia. R/O hematologic malignancy.", date(2024, 11, 14), "APPROVE", "Appropriate diagnostic procedure for unexplained cytopenias.", "URGENT", 3, "APPROVED"),
    ("PA-044", "1014", "PROV-135", "Dr. Daniel Martinez", "71250", "CT chest without contrast", '["R05"]', "Chronic cough >8 weeks. Abnormal chest x-ray. R/O malignancy.", date(2024, 11, 15), "APPROVE", "Appropriate imaging for abnormal CXR and chronic cough.", "STANDARD", 4, "APPROVED"),
    ("PA-045", "1015", "PROV-137", "Dr. Ryan Thomas", "63047", "Cervical laminectomy", '["M50.02"]', "Cervical myelopathy. Progressive neurologic deficit. MRI-confirmed stenosis.", date(2024, 11, 16), "APPROVE", "Medically necessary spinal decompression. Progressive myelopathy.", "URGENT", 2, "APPROVED"),
    ("PA-046", "1016", "PROV-138", "Dr. Laura Jackson", "80053", "Comprehensive metabolic panel", '["E11.9"]', "Type 2 diabetes. Routine monitoring.", date(2024, 11, 17), "APPROVE", "Appropriate lab monitoring for diabetes management.", "STANDARD", 2, "APPROVED"),
    ("PA-047", "1017", "PROV-139", "Dr. Kevin Harris", "51798", "Urodynamic testing", '["N31.9"]', "Neurogenic bladder. Spinal cord injury. Baseline assessment needed.", date(2024, 11, 18), "APPROVE", "Appropriate diagnostic testing for neurogenic bladder.", "STANDARD", 4, "APPROVED"),
    ("PA-048", "1018", "PROV-140", "Dr. Michelle Clark", "96567", "Photodynamic therapy", '["L57.0"]', "Actinic keratoses. Multiple lesions. Field treatment indicated.", date(2024, 11, 19), "APPROVE", "Appropriate treatment for multiple actinic keratoses.", "STANDARD", 4, "APPROVED"),
    ("PA-049", "1019", "PROV-141", "Dr. Brian Lewis", "67228", "Laser photocoagulation", '["H35.32"]', "Diabetic retinopathy. Proliferative changes. High risk for vision loss.", date(2024, 11, 20), "APPROVE", "Medically necessary treatment for proliferative diabetic retinopathy.", "URGENT", 3, "APPROVED"),
    ("PA-050", "1020", "PROV-142", "Dr. Nicole Walker", "64635", "Spinal cord stimulator trial", '["M54.5"]', "Failed back surgery syndrome. Refractory pain. Failed all conservative measures.", date(2024, 11, 21), "PENDING_REVIEW", "High-cost pain management device. Requires pain management peer review.", "STANDARD", 3, "REVIEW_REQUIRED"),
]

pa_df = spark.createDataFrame(pa_data,
    ["pa_id", "member_id", "provider_id", "provider_name", "procedure_code", "procedure_description", 
     "diagnosis_codes", "clinical_notes", "requested_date", "decision", "decision_reason", 
     "urgency", "decision_time_seconds", "status"])

pa_df.write.mode("append").saveAsTable(f"{CATALOG}.{SCHEMA}.prior_authorizations")

print(f"✅ prior_authorizations table created with {pa_df.count()} PA records")
```

---

## Cell 6: Create clinical_guidelines Table (Python)

```python
# Create clinical_guidelines table with inline data

spark.sql(f"""
CREATE TABLE {CATALOG}.{SCHEMA}.clinical_guidelines (
    guideline_id STRING NOT NULL,
    guideline_name STRING,
    procedure_code STRING,
    procedure_category STRING,
    criteria_text STRING,
    requires_review BOOLEAN,
    auto_approve_eligible BOOLEAN,
    review_timeframe_days INT,
    effective_date DATE
)
COMMENT 'Clinical guidelines for prior authorization'
""")

# Generate 20 sample guidelines inline
guidelines_data = [
    ("G-2024-MRI-001", "MRI Knee Authorization", "73721", "Diagnostic Imaging", "Criteria: 1) Documented knee pain >3 months, 2) Failed conservative treatment (PT and/or NSAIDs), 3) Clinical exam supports need for imaging", False, True, 0, date(2024, 1, 1)),
    ("G-2024-ORTHO-001", "Total Knee Replacement", "27447", "Orthopedic Surgery", "Criteria: 1) Severe OA (Kellgren-Lawrence Grade 3-4), 2) Failed conservative treatment >6 months, 3) Significantly affecting ADLs", True, False, 3, date(2024, 1, 1)),
    ("G-2024-CARDIO-EMERG", "Emergency Cardiac Intervention", "92928", "Cardiology", "Emergency cardiac procedures auto-approved. Retrospective review for medical necessity.", False, True, 0, date(2024, 1, 1)),
    ("G-2024-MRI-002", "MRI Brain Authorization", "70551", "Diagnostic Imaging", "Red flag symptoms auto-approve. Standard cases require clinical review.", True, False, 1, date(2024, 1, 1)),
    ("G-2024-WOUND-001", "Diabetic Wound Care", "11042", "Wound Care", "Criteria: 1) Diabetic ulcer with complications, 2) Failed outpatient treatment, 3) Exposed bone/tendon", False, True, 0, date(2024, 1, 1)),
    ("G-2024-ECHO-001", "Echocardiogram Authorization", "93306", "Diagnostic Imaging", "Criteria: 1) New cardiac symptoms, 2) Abnormal EKG or biomarkers, 3) Evaluation of known cardiac disease", False, True, 0, date(2024, 1, 1)),
    ("G-2024-CARDIAC-CT", "Cardiac CT Angiography", "64483", "Diagnostic Imaging", "Criteria: 1) Chest pain with intermediate pretest probability, 2) Abnormal stress test, 3) Unable to undergo invasive cath", False, True, 0, date(2024, 1, 1)),
    ("G-2024-MAMMO-001", "Diagnostic Mammogram", "77065", "Diagnostic Imaging", "Auto-approve for palpable mass, abnormal screening, or high-risk patients", False, True, 0, date(2024, 1, 1)),
    ("G-2024-GI-001", "Upper Endoscopy", "43239", "Gastroenterology", "Criteria: 1) GERD with alarm symptoms, 2) Failed PPI therapy, 3) R/O Barrett's esophagus", False, True, 0, date(2024, 1, 1)),
    ("G-2024-PSYCH-001", "Intensive Psychotherapy", "90837", "Mental Health", "Criteria: 1) Moderate to severe mental illness, 2) Failed initial treatment, 3) Suicidal ideation or safety concerns", False, True, 0, date(2024, 1, 1)),
    ("G-2024-ORTHO-002", "Knee Arthroscopy", "29881", "Orthopedic Surgery", "Criteria: 1) MRI-confirmed tear, 2) Mechanical symptoms, 3) Failed conservative treatment", False, True, 0, date(2024, 1, 1)),
    ("G-2024-PT-001", "Physical Therapy", "97110", "Rehabilitation", "12-20 visits approved for post-surgical rehab or acute injury", False, True, 0, date(2024, 1, 1)),
    ("G-2024-ONCO-001", "Chemotherapy Administration", "96413", "Oncology", "Criteria: 1) Confirmed cancer diagnosis, 2) NCCN guideline-concordant regimen, 3) Appropriate staging", False, True, 0, date(2024, 1, 1)),
    ("G-2024-PULM-001", "Pulmonary Function Testing", "94729", "Pulmonology", "Criteria: 1) Diagnosis or management of lung disease, 2) Pre-operative assessment, 3) Disability evaluation", False, True, 0, date(2024, 1, 1)),
    ("G-2024-INJECT-001", "Major Joint Injection", "20610", "Pain Management", "Criteria: 1) OA or inflammatory arthritis, 2) Failed oral NSAIDs, 3) Not candidate for surgery", False, True, 0, date(2024, 1, 1)),
    ("G-2024-NEURO-EMERG", "Emergency Neurosurgery", "63030", "Neurosurgery", "Auto-approve for cauda equina, progressive deficit, or spinal cord compression", False, True, 0, date(2024, 1, 1)),
    ("G-2024-SCREEN-001", "Bone Density Screening", "78306", "Preventive Care", "Auto-approve for age-appropriate screening per USPSTF guidelines", False, True, 0, date(2024, 1, 1)),
    ("G-2024-URO-001", "Cystoscopy Diagnostic", "52000", "Urology", "Criteria: 1) Hematuria, 2) Recurrent UTIs, 3) R/O bladder pathology", False, True, 0, date(2024, 1, 1)),
    ("G-2024-DERM-001", "Mohs Micrographic Surgery", "17311", "Dermatology", "Criteria: 1) High-risk skin cancer location, 2) Recurrent cancer, 3) Poorly defined borders", False, True, 0, date(2024, 1, 1)),
    ("G-2024-OPHTHO-001", "Cataract Surgery", "66984", "Ophthalmology", "Criteria: 1) Visual acuity 20/50 or worse, 2) Cataract causing functional impairment, 3) Affecting ADLs", False, True, 0, date(2024, 1, 1)),
]

guidelines_df = spark.createDataFrame(guidelines_data,
    ["guideline_id", "guideline_name", "procedure_code", "procedure_category", "criteria_text", 
     "requires_review", "auto_approve_eligible", "review_timeframe_days", "effective_date"])

guidelines_df.write.mode("append").saveAsTable(f"{CATALOG}.{SCHEMA}.clinical_guidelines")

print(f"✅ clinical_guidelines table created with {guidelines_df.count()} guidelines")
```

---

## Cell 7: Create pa_decision_log Table (Python)

```python
# Create pa_decision_log table (empty for now, will be populated by function)

spark.sql(f"""
CREATE TABLE {CATALOG}.{SCHEMA}.pa_decision_log (
    decision_id STRING NOT NULL,
    pa_id STRING NOT NULL,
    decision STRING,
    decision_method STRING,
    decision_timestamp TIMESTAMP,
    decision_maker STRING,
    confidence_score DOUBLE,
    reasoning STRING,
    review_time_seconds INT
)
COMMENT 'Audit log of all PA decisions'
""")

print("✅ pa_decision_log table created (empty - will be populated by PA workflow)")
```

---

## Cell 8: Verify All Tables (Python)

```python
# Verify all tables created and show record counts

print("📊 Table Summary:\n")

tables = ["pa_members", "pa_providers", "prior_authorizations", "clinical_guidelines", "pa_decision_log"]

for table in tables:
    count = spark.table(f"{CATALOG}.{SCHEMA}.{table}").count()
    print(f"  {table}: {count} records")

print("\n✅ All tables created successfully!")

# Show sample data
print("\n📋 Sample PA Records:")
display(spark.sql(f"""
    SELECT pa_id, member_id, procedure_code, procedure_description, decision, urgency, decision_time_seconds
    FROM {CATALOG}.{SCHEMA}.prior_authorizations
    LIMIT 5
"""))
```

---

## Cell 9: Create check_pa_eligibility Function (Python)

```python
# Create check_pa_eligibility function

spark.sql(f"DROP FUNCTION IF EXISTS {CATALOG}.{SCHEMA}.check_pa_eligibility")

sqlstr = f"""
CREATE OR REPLACE FUNCTION {CATALOG}.{SCHEMA}.check_pa_eligibility(
    input_member_id STRING,
    input_service_date DATE
)
RETURNS TABLE(
    is_eligible BOOLEAN,
    plan_type STRING,
    plan_status STRING,
    coverage_effective_date DATE,
    message STRING
)
COMMENT 'Check if member is eligible for service on given date'
RETURN (
    SELECT 
        CASE 
            WHEN m.member_id IS NOT NULL 
                AND (m.plan_termination_date IS NULL OR input_service_date <= m.plan_termination_date)
                AND input_service_date >= m.plan_effective_date
            THEN TRUE 
            ELSE FALSE 
        END as is_eligible,
        m.plan_id as plan_type,
        m.plan_status,
        m.plan_effective_date as coverage_effective_date,
        CASE 
            WHEN m.member_id IS NULL THEN 'Member not found'
            WHEN m.plan_status != 'ACTIVE' THEN 'Plan not active'
            WHEN input_service_date < m.plan_effective_date THEN 'Service date before coverage effective date'
            WHEN m.plan_termination_date IS NOT NULL AND input_service_date > m.plan_termination_date THEN 'Service date after coverage termination'
            ELSE 'Active coverage - eligible for services'
        END as message
    FROM {CATALOG}.{SCHEMA}.pa_members m
    WHERE m.member_id = input_member_id
    LIMIT 1
);
"""

spark.sql(sqlstr)
print("✅ check_pa_eligibility function created")

# Test it
print("\n🧪 Testing check_pa_eligibility:")
display(spark.sql(f"SELECT * FROM {CATALOG}.{SCHEMA}.check_pa_eligibility('1001', '2024-10-15')"))
```

---

## Cell 10: Create get_similar_pa_cases Function (Python)

```python
# Create get_similar_pa_cases function

spark.sql(f"DROP FUNCTION IF EXISTS {CATALOG}.{SCHEMA}.get_similar_pa_cases")

sqlstr = f"""
CREATE OR REPLACE FUNCTION {CATALOG}.{SCHEMA}.get_similar_pa_cases(
    input_procedure_code STRING,
    limit_count INT
)
RETURNS TABLE(
    pa_id STRING,
    decision STRING,
    decision_reason STRING,
    decision_time_seconds INT,
    similarity_score DOUBLE
)
COMMENT 'Find similar past PA cases for reference'
RETURN (
    SELECT 
        pa_id,
        decision,
        decision_reason,
        decision_time_seconds,
        1.0 as similarity_score
    FROM {CATALOG}.{SCHEMA}.prior_authorizations
    WHERE procedure_code = input_procedure_code
        AND status IN ('APPROVED', 'REVIEW_REQUIRED')
        AND decision IS NOT NULL
    ORDER BY requested_date DESC
    LIMIT limit_count
);
"""

spark.sql(sqlstr)
print("✅ get_similar_pa_cases function created")

# Test it
print("\n🧪 Testing get_similar_pa_cases:")
display(spark.sql(f"SELECT * FROM {CATALOG}.{SCHEMA}.get_similar_pa_cases('73721', 5)"))
```

---

## Cell 11: Create get_clinical_guideline Function (Python)

```python
# Create get_clinical_guideline function

spark.sql(f"DROP FUNCTION IF EXISTS {CATALOG}.{SCHEMA}.get_clinical_guideline")

sqlstr = f"""
CREATE OR REPLACE FUNCTION {CATALOG}.{SCHEMA}.get_clinical_guideline(
    input_procedure_code STRING
)
RETURNS TABLE(
    guideline_id STRING,
    guideline_name STRING,
    criteria_text STRING,
    requires_review BOOLEAN,
    auto_approve_eligible BOOLEAN,
    review_timeframe_days INT
)
COMMENT 'Get clinical guideline for a procedure code'
RETURN (
    SELECT 
        guideline_id,
        guideline_name,
        criteria_text,
        requires_review,
        auto_approve_eligible,
        review_timeframe_days
    FROM {CATALOG}.{SCHEMA}.clinical_guidelines
    WHERE procedure_code = input_procedure_code
        AND effective_date <= CURRENT_DATE()
    ORDER BY effective_date DESC
    LIMIT 1
);
"""

spark.sql(sqlstr)
print("✅ get_clinical_guideline function created")

# Test it
print("\n🧪 Testing get_clinical_guideline:")
display(spark.sql(f"SELECT * FROM {CATALOG}.{SCHEMA}.get_clinical_guideline('73721')"))
```

---

## Cell 12: Create get_pa_analytics Function (Python)

```python
# Create get_pa_analytics function

spark.sql(f"DROP FUNCTION IF EXISTS {CATALOG}.{SCHEMA}.get_pa_analytics")

sqlstr = f"""
CREATE OR REPLACE FUNCTION {CATALOG}.{SCHEMA}.get_pa_analytics(
    start_date DATE,
    end_date DATE
)
RETURNS TABLE(
    total_pas INT,
    approved INT,
    denied INT,
    pending_review INT,
    avg_decision_time_seconds DOUBLE,
    auto_approval_rate DOUBLE,
    cost_savings DOUBLE
)
COMMENT 'Get PA analytics for date range'
RETURN (
    SELECT 
        CAST(COUNT(*) AS INT) as total_pas,
        CAST(SUM(CASE WHEN decision = 'APPROVE' THEN 1 ELSE 0 END) AS INT) as approved,
        CAST(SUM(CASE WHEN decision = 'DENY' THEN 1 ELSE 0 END) AS INT) as denied,
        CAST(SUM(CASE WHEN decision = 'PENDING_REVIEW' THEN 1 ELSE 0 END) AS INT) as pending_review,
        AVG(decision_time_seconds) as avg_decision_time_seconds,
        (SUM(CASE WHEN decision_time_seconds < 30 THEN 1 ELSE 0 END) * 100.0 / COUNT(*)) as auto_approval_rate,
        (COUNT(*) * 35.0) as cost_savings
    FROM {CATALOG}.{SCHEMA}.prior_authorizations
    WHERE requested_date BETWEEN start_date AND end_date
        AND decision IS NOT NULL
);
"""

spark.sql(sqlstr)
print("✅ get_pa_analytics function created")

# Test it
print("\n🧪 Testing get_pa_analytics:")
display(spark.sql(f"SELECT * FROM {CATALOG}.{SCHEMA}.get_pa_analytics('2024-10-01', '2024-11-30')"))
```

---

## Cell 13: Create submit_pa_request Function (Python)

```python
# Create submit_pa_request function

spark.sql(f"DROP FUNCTION IF EXISTS {CATALOG}.{SCHEMA}.submit_pa_request")

sqlstr = f"""
CREATE OR REPLACE FUNCTION {CATALOG}.{SCHEMA}.submit_pa_request(
    input_member_id STRING,
    input_procedure_code STRING
)
RETURNS STRING
COMMENT 'Generate a new PA ID for request submission'
RETURN (
    CONCAT('PA-', input_member_id, '-', CAST(UNIX_TIMESTAMP() AS STRING))
);
"""

spark.sql(sqlstr)
print("✅ submit_pa_request function created")

# Test it
print("\n🧪 Testing submit_pa_request:")
display(spark.sql(f"SELECT {CATALOG}.{SCHEMA}.submit_pa_request('1001', '73721') as new_pa_id"))
```

---

## Cell 14: Verify All Functions (Python)

```python
# List all functions created
from pyspark.sql.functions import col

functions = spark.sql(f"SHOW FUNCTIONS IN {CATALOG}.{SCHEMA}").filter(
    col("function").contains("pa") | 
    col("function").contains("eligibility") | 
    col("function").contains("guideline")
)

print("\n✅ RTPA Functions Created:")
display(functions)

print("\n📊 Final Summary:")
print(f"  Catalog: {CATALOG}")
print(f"  Schema: {SCHEMA}")
print(f"  Tables Created: 5")
print(f"    - pa_members: 30 records")
print(f"    - pa_providers: 20 records")
print(f"    - prior_authorizations: 50 records")
print(f"    - clinical_guidelines: 20 records")
print(f"    - pa_decision_log: 0 records (audit log)")
print(f"  Functions Created: 5")
print(f"    - check_pa_eligibility")
print(f"    - get_similar_pa_cases")
print(f"    - get_clinical_guideline")
print(f"    - get_pa_analytics")
print(f"    - submit_pa_request")
print("\n🎉 RTPA Setup Complete! Ready for Streamlit UI!")
```

---

## Cell 15: Create Volume for Knowledge Assistant Content (Python)

```python
# Create Volume in payor_pa schema for Knowledge Assistant content
VOLUME_NAME = "rtpa_knowledge"

# Create volume if not exists
spark.sql(f"""
CREATE VOLUME IF NOT EXISTS {CATALOG}.{SCHEMA}.{VOLUME_NAME}
COMMENT 'Knowledge Assistant content for RTPA feature'
""")

print(f"✅ Volume created: {CATALOG}.{SCHEMA}.{VOLUME_NAME}")

# Set the volume path
VOLUME_PATH = f"/Volumes/{CATALOG}/{SCHEMA}/{VOLUME_NAME}"
print(f"📁 Volume path: {VOLUME_PATH}")
```

---

## Cell 16: Write Knowledge Assistant Content to Volume (Python)

```python
# Write Knowledge Assistant content directly to Volume
# No need to change anything - uses VOLUME_PATH from previous cell!

# PA Clinical Guidelines Content
pa_clinical_guidelines_content = """PRIOR AUTHORIZATION CLINICAL GUIDELINES
Healthcare Payor System - 2024 Guidelines

==============================================
MRI IMAGING GUIDELINES
==============================================

MRI KNEE (CPT 73721)
Medical Necessity Criteria:
- Documented knee pain persisting for at least 3 months
- Failed conservative treatment including:
  * Physical therapy (minimum 6 weeks)
  * NSAIDs or other anti-inflammatory medications
  * Activity modification
- Clinical examination findings supporting need for advanced imaging:
  * Joint line tenderness
  * Positive McMurray test
  * Limited range of motion
  * Joint effusion
- Rule out: Meniscal tear, ligament injury, cartilage damage

Contraindications:
- Active infection
- Recent trauma (x-ray first)
- Pacemaker or metal implants (unless MRI-safe)

Auto-Approval: YES
Review Required: NO
Turnaround Time: Immediate

---

MRI LUMBAR SPINE (CPT 72148)
Medical Necessity Criteria:
- Low back pain with radiculopathy symptoms >6 weeks
- Failed conservative treatment:
  * Physical therapy
  * Oral medications
  * Activity modification
- Neurologic findings present:
  * Positive straight leg raise
  * Dermatomal sensory changes
  * Motor weakness
  * Reflex abnormalities
- Considering surgical intervention or epidural injection

Auto-Approval: YES (if criteria met)
Review Required: NO
Turnaround Time: Immediate

---

MRI BRAIN (CPT 70551)
Medical Necessity Criteria:
Red Flag Symptoms (Auto-Approve):
- Sudden severe headache ("worst headache of life")
- Headache with neurologic deficits
- New onset seizures
- Acute vision changes
- Suspected stroke or TIA

Standard Criteria (Review Recommended):
- Chronic migraines with change in pattern
- Persistent headaches unresponsive to treatment
- Dizziness with neurologic symptoms

Auto-Approval: YES for red flags
Review Required: YES for chronic conditions
Turnaround Time: 2-4 hours for standard

==============================================
ORTHOPEDIC SURGERY GUIDELINES
==============================================

KNEE ARTHROSCOPY (CPT 29881)
Medical Necessity Criteria:
- MRI-confirmed diagnosis:
  * Meniscal tear (particularly bucket-handle)
  * ACL/PCL/MCL/LCL tear
  * Loose bodies
  * Cartilage damage
- Mechanical symptoms:
  * Locking
  * Catching
  * Giving way
- Failed conservative treatment (6-8 weeks)
- Appropriate surgical candidate

Auto-Approval: YES (with MRI confirmation)
Review Required: NO
Turnaround Time: Immediate

---

TOTAL KNEE REPLACEMENT (CPT 27447)
Medical Necessity Criteria:
- Severe osteoarthritis (Kellgren-Lawrence Grade 3 or 4)
- Radiographic evidence of:
  * Joint space narrowing
  * Osteophyte formation
  * Subchondral sclerosis
  * Bone-on-bone contact
- Failed conservative treatment >12 months:
  * Physical therapy
  * Weight management
  * NSAIDs/analgesics
  * Intra-articular injections
- Significantly affecting activities of daily living
- Appropriate surgical candidate

Auto-Approval: NO (high-cost procedure)
Review Required: YES
Turnaround Time: 3 business days

---

TOTAL HIP REPLACEMENT (CPT 27130)
Medical Necessity Criteria:
- Severe hip osteoarthritis or avascular necrosis
- Radiographic evidence of severe joint degeneration
- Failed conservative treatment >12 months
- Significantly affecting mobility and quality of life
- Appropriate surgical candidate

Auto-Approval: NO (high-cost procedure)
Review Required: YES
Turnaround Time: 3 business days

==============================================
CARDIAC PROCEDURES
==============================================

CORONARY ANGIOPLASTY WITH STENT (CPT 92928)
Medical Necessity Criteria:
Emergency (Auto-Approve):
- STEMI or NSTEMI
- Unstable angina with high-risk features
- Cardiogenic shock
- Acute coronary syndrome

Elective (Review Required):
- Stable angina with positive stress test
- >70% stenosis in major vessel
- Failed medical management

Auto-Approval: YES for emergency
Review Required: YES for elective
Turnaround Time: Immediate for emergency, 2 days for elective

---

CORONARY ARTERY BYPASS GRAFT (CPT 33533)
Medical Necessity Criteria:
- Left main disease >50% stenosis
- Triple vessel disease
- Two-vessel disease with proximal LAD involvement
- Not candidate for PCI
- Appropriate surgical candidate

Auto-Approval: NO (major surgery)
Review Required: YES
Turnaround Time: 2-3 business days

==============================================
GASTROENTEROLOGY PROCEDURES
==============================================

UPPER ENDOSCOPY (CPT 43239)
Medical Necessity Criteria:
Alarm Symptoms (Auto-Approve):
- GI bleeding
- Dysphagia
- Unintentional weight loss
- Persistent vomiting
- Anemia

Standard Indications:
- GERD refractory to PPI therapy >8 weeks
- Barrett's esophagus surveillance
- Celiac disease screening with positive serology

Auto-Approval: YES for alarm symptoms
Review Required: NO for standard indications
Turnaround Time: Immediate

---

COLONOSCOPY (CPT 45378)
Medical Necessity Criteria:
- Age-appropriate screening (age 45-75)
- Family history of colorectal cancer
- Personal history of polyps
- Alarm symptoms:
  * Rectal bleeding
  * Change in bowel habits
  * Unexplained weight loss
  * Iron deficiency anemia
- IBD surveillance

Auto-Approval: YES
Review Required: NO
Turnaround Time: Immediate

==============================================
WOUND CARE
==============================================

DEBRIDEMENT DIABETIC FOOT ULCER (CPT 11042)
Medical Necessity Criteria:
- Diabetic foot ulcer with complications:
  * Exposed bone or tendon
  * Signs of infection
  * Non-healing despite outpatient care
- Wagner grade 2 or higher
- Failed conservative wound care
- Vascular assessment completed

Auto-Approval: YES (urgent care)
Review Required: NO
Turnaround Time: Immediate

==============================================
MENTAL HEALTH SERVICES
==============================================

INTENSIVE PSYCHOTHERAPY (CPT 90837)
Medical Necessity Criteria:
- Major depressive disorder (moderate to severe)
- Bipolar disorder
- PTSD
- Severe anxiety disorders
- Failed initial medication trial
- Suicidal ideation or safety concerns
- Functional impairment

Auto-Approval: YES
Review Required: NO
Sessions Approved: 12 initially, then review
Turnaround Time: Immediate

==============================================
SPECIALTY PHARMACY
==============================================

BIOLOGIC MEDICATIONS
Medical Necessity Criteria:
- Diagnosis confirmed by specialist
- Failed conventional therapy
- No contraindications
- Appropriate monitoring plan in place
- Medication on formulary or medical exception granted

Auto-Approval: NO (high-cost)
Review Required: YES (pharmacy benefit manager)
Turnaround Time: 2-3 business days

==============================================
SLEEP MEDICINE
==============================================

SLEEP STUDY (CPT 95810)
Medical Necessity Criteria:
- Suspected obstructive sleep apnea:
  * Excessive daytime sleepiness
  * Loud snoring
  * Witnessed apneas
  * Morning headaches
- High-risk comorbidities (HTN, CAD, obesity)
- Epworth Sleepiness Scale >10

Auto-Approval: YES
Review Required: NO
Turnaround Time: Immediate

==============================================
OBSTETRIC IMAGING
==============================================

FETAL ULTRASOUND (CPT 76805)
Medical Necessity Criteria:
- Routine prenatal screening (1 per trimester)
- High-risk pregnancy monitoring
- Suspected fetal abnormality
- Pregnancy complications

Auto-Approval: YES
Review Required: NO
Turnaround Time: Immediate

==============================================
EMERGENCY PROTOCOLS
==============================================

AUTO-APPROVED EMERGENCY SERVICES:
- Trauma care
- Stroke (tPA, thrombectomy)
- STEMI/cardiac emergencies
- Sepsis/septic shock
- Acute respiratory failure
- Cauda equina syndrome
- Acute surgical abdomen
- Severe bleeding

All emergency services are auto-approved with retrospective review for medical necessity.
"""

# PA Policies and Procedures Content
pa_policies_procedures_content = """PRIOR AUTHORIZATION POLICIES AND PROCEDURES
Healthcare Payor System - 2024

==============================================
GENERAL PA POLICIES
==============================================

SERVICES REQUIRING PRIOR AUTHORIZATION:
- Advanced imaging (MRI, CT, PET scans)
- Elective inpatient admissions
- Outpatient surgeries (most)
- Specialty medications/biologics
- Durable medical equipment >$1000
- Home health services
- Skilled nursing facility stays
- Select outpatient procedures

SERVICES NOT REQUIRING PA:
- Emergency care
- Preventive care
- Primary care office visits
- Basic lab tests
- X-rays
- Maternity care (routine)

==============================================
PA TURNAROUND TIMES
==============================================

Standard Requests:
- Target: <30 seconds (auto-decision)
- Maximum: 14 calendar days (regulatory)

Urgent Requests:
- Target: <30 seconds (auto-decision)
- Maximum: 72 hours (regulatory)

Emergency Requests:
- Immediate (no PA required, retro-review)

==============================================
DECISION CATEGORIES
==============================================

APPROVED:
- All criteria met
- Medically necessary
- Covered benefit
- Provider receives approval number
- Valid for specified timeframe

DENIED:
- Criteria not met
- Not medically necessary
- Not a covered benefit
- Experimental/investigational
- Appeal rights provided

PENDING REVIEW:
- Complex case requiring clinical review
- High-cost procedure
- Missing information
- Assigned to medical reviewer
- Timeframe provided

==============================================
APPEAL PROCESS
==============================================

Member/Provider Rights:
- Internal appeal (first level)
- External review (independent)
- Expedited appeals for urgent cases

Timeframes:
- Submit appeal: 180 days from denial
- Decision: 30 days (standard), 72 hours (urgent)

==============================================
MEDICAL NECESSITY DEFINITION
==============================================

Services are medically necessary if:
1. Appropriate for symptoms/diagnosis
2. Consistent with accepted standards of care
3. Not primarily for convenience
4. Most appropriate level of service
5. Evidence-based

==============================================
RETROACTIVE REVIEW POLICY
==============================================

Emergency services are reviewed after delivery:
- No PA required at time of service
- Reviewed for medical necessity
- Rarely denied if true emergency

==============================================
EXPERIMENTAL/INVESTIGATIONAL
==============================================

Services are considered experimental if:
- Not FDA-approved for indication
- Insufficient evidence of efficacy
- Not accepted standard of care
- Under investigation in clinical trials

These services are typically not covered unless part of approved clinical trial.
"""

# Write files to Volume
dbutils.fs.put(f"{VOLUME_PATH}/pa_clinical_guidelines.txt", pa_clinical_guidelines_content, overwrite=True)
dbutils.fs.put(f"{VOLUME_PATH}/pa_policies_procedures.txt", pa_policies_procedures_content, overwrite=True)

print(f"✅ Knowledge Assistant content written to: {VOLUME_PATH}")
print(f"  - pa_clinical_guidelines.txt ({len(pa_clinical_guidelines_content)} characters)")
print(f"  - pa_policies_procedures.txt ({len(pa_policies_procedures_content)} characters)")
print(f"\n📚 Next: Add these files to your Knowledge Assistant endpoint!")
```

---

## Cell 17: Sample Queries (Python)

```python
# Sample queries to demonstrate the system

print("📋 Sample Query 1: Check member eligibility")
display(spark.sql(f"""
    SELECT * FROM {CATALOG}.{SCHEMA}.check_pa_eligibility('1001', '2024-10-15')
"""))

print("\n📋 Sample Query 2: Find similar PA cases for MRI Knee")
display(spark.sql(f"""
    SELECT * FROM {CATALOG}.{SCHEMA}.get_similar_pa_cases('73721', 3)
"""))

print("\n📋 Sample Query 3: Get clinical guideline for procedure")
display(spark.sql(f"""
    SELECT * FROM {CATALOG}.{SCHEMA}.get_clinical_guideline('27447')
"""))

print("\n📋 Sample Query 4: PA Analytics for October-November 2024")
display(spark.sql(f"""
    SELECT * FROM {CATALOG}.{SCHEMA}.get_pa_analytics('2024-10-01', '2024-11-30')
"""))

print("\n📋 Sample Query 5: Recent PA decisions")
display(spark.sql(f"""
    SELECT pa_id, member_id, procedure_description, decision, urgency, decision_time_seconds
    FROM {CATALOG}.{SCHEMA}.prior_authorizations
    ORDER BY requested_date DESC
    LIMIT 10
"""))

print("\n✅ All sample queries executed successfully!")
```

---

## 🎉 Setup Complete!

**What you have now:**
- ✅ Catalog: `my_catalog`
- ✅ Schema: `payor_pa`
- ✅ 5 tables with 120 total records
- ✅ 5 UC functions ready to use
- ✅ 2 Knowledge Assistant content files written to Volume
- ✅ Fully self-contained demo environment

**Next Steps:**

1. **Update `config.py` in your Streamlit app:**
   ```python
   UC_CATALOG = "my_catalog"
   UC_SCHEMA = "payor_pa"
   ```

2. **Add Volume files to Knowledge Assistant:**
   - Go to **Serving** → **Endpoints** → Your Knowledge Assistant
   - Click **"Add Documents"**
   - Browse to: `/Volumes/my_catalog/payor_pa/rtpa_knowledge`
   - Select:
     - `pa_clinical_guidelines.txt`
     - `pa_policies_procedures.txt`
   - Wait for indexing to complete (~2-5 minutes)

3. **Start Streamlit app:**
   ```bash
   streamlit run enhanced_healthcare_payor_app_mcp.py
   ```

**Total time:** ~5-10 minutes to run all cells!

**Volume created:** `/Volumes/my_catalog/payor_pa/rtpa_knowledge`

**100% Self-Contained:** No CSV uploads, no file dependencies, no manual data entry, no path configuration! 🎯
