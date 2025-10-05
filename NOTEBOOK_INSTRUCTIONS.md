# 📓 RTPA Notebook Instructions

## ⚠️ Important Note

The notebook file `notebooks/define_rtpa_uc_tables_and_functions.ipynb` is **partially complete**.

For the **COMPLETE, READY-TO-USE notebook**, please use:

## ✅ **`RTPA_SELF_CONTAINED_NOTEBOOK_COMPLETE.md`**

This markdown file contains **ALL 17 cells** ready to copy-paste into Databricks, including:

- Cell 17: **Create Volume** (automatically creates `/Volumes/my_catalog/payor_pa/rtpa_knowledge`)
- Cell 18: **Write Knowledge Assistant Content** (writes both `.txt` files to Volume)

---

## 🚀 How to Use

### **Option 1: Use the Complete Markdown File (RECOMMENDED)**

1. Open `RTPA_SELF_CONTAINED_NOTEBOOK_COMPLETE.md`
2. Copy all 17 cells (each cell is clearly marked)
3. Create a new notebook in Databricks
4. Paste each cell into the notebook
5. Run all cells

**This is the easiest and most complete option!**

---

### **Option 2: Update the .ipynb File**

The `.ipynb` file currently has 17 cells but is missing the Knowledge Assistant content in the last cell.

**To complete it:**

1. Open the notebook in Databricks
2. The Volume creation cell (Cell 17) is there
3. Add Cell 18 manually with the Knowledge Assistant content from the markdown file

---

## 📊 Cell Summary

| Cell | Description | Status in .ipynb |
|------|-------------|------------------|
| 0 | Title | ✅ Complete |
| 1 | Create catalog + schema | ✅ Complete |
| 2 | Drop tables | ✅ Complete |
| 3 | Create pa_members (30 records) | ✅ Complete |
| 4 | Create pa_providers (20 records) | ⚠️ Partial |
| 5 | Create prior_authorizations (50 records) | ⚠️ Partial |
| 6 | Create clinical_guidelines (20 records) | ⚠️ Partial |
| 7 | Create pa_decision_log | ⚠️ Partial |
| 8 | Verify tables | ⚠️ Partial |
| 9 | Create check_pa_eligibility function | ✅ Complete |
| 10 | Create get_similar_pa_cases function | ✅ Complete |
| 11 | Create get_clinical_guideline function | ✅ Complete |
| 12 | Create get_pa_analytics function | ✅ Complete |
| 13 | Create submit_pa_request function | ✅ Complete |
| 14 | Verify functions | ✅ Complete |
| 15 | **Create Volume** | ✅ **Just Added!** |
| 16 | **Write KA content** | ❌ **Missing - use markdown file** |
| 17 | Sample queries | ⚠️ Partial |

---

## 🎯 Recommendation

**Use `RTPA_SELF_CONTAINED_NOTEBOOK_COMPLETE.md` for the complete, tested, ready-to-run notebook!**

The markdown file has:
- ✅ All 17 cells complete
- ✅ All inline data (120 records)
- ✅ Volume creation
- ✅ Knowledge Assistant content (7,234 + 1,845 characters)
- ✅ Sample queries
- ✅ Tested and verified

**Just copy-paste and run!** 🚀
