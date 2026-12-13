# Quick Start: Multiple Company Settings

## 🚀 Getting Started (2 Minutes)

### Step 1: Run the Application
```bash
cd quotation_generator
python -m streamlit run app.py
```

The app will start at `http://localhost:8501`

### Step 2: Navigate to Company Settings
1. Click on **"Company Settings"** in the left sidebar
2. You'll see three tabs at the top

## 📋 Main Workflow

### Add a New Company (First Time Setup)

Go to **"Add New Company"** tab and fill in:

| Field | Example | Required? |
|-------|---------|-----------|
| Company Name | Aayam Sustainable Energy | ✅ Yes |
| Company Address | No. 133D, Coimbatore | ✅ Yes |
| CIN | U27101TZ2025PTC036168 | ❌ No |
| GSTIN | 33ABDCA8409J1ZO | ✅ Yes |
| PAN | ABDCA8409J | ❌ No |
| Email | contact@company.com | ❌ No |
| State | Tamil Nadu | ❌ No |
| State Code | 33 | ❌ No |
| Quotation Prefix | ASE-Q | ✅ Yes |
| Authorised Signatory | Authorised Signatory | ❌ No |
| Company Logo | logo.png | ❌ No |
| Set as default | ☑️ Checked | - |

**Click "Add Company"** ✅

### Create a Quotation Using Company

1. Go to **"Create Quotation"** tab
2. **Select a company** from the dropdown at the top (you'll see your new company!)
3. Fill in all quotation details as before
4. Generate and download PDF

### Add Another Company

Repeat the same process in **"Add New Company"** tab:
1. Use different company details
2. Use different quotation prefix (e.g., TS-Q instead of ASE-Q)
3. Click "Add Company"

### Edit/Delete Company

Go to **"Manage Companies"** tab:
- Click on company name to expand
- Edit any field
- Click "Save Changes" to update
- Click "Delete Company" to remove (only if you have another company)

### Change Default Company

Go to **"All Companies"** tab:
- Find the company you want as default
- Click **"Select"** button
- Company will show 🌟 (Default)

## 🎯 Real-World Example

### Scenario: You have 2 businesses

**Company 1: Aayam Sustainable Energy**
- GSTIN: 33ABDCA8409J1ZO
- Prefix: ASE-Q
- State: Tamil Nadu (33)

**Company 2: Tech Solutions Ltd**
- GSTIN: 33TECH1234567890
- Prefix: TS-Q
- State: Maharashtra (27)

### Setup Process:

1. **Add First Company (Aayam)**
   - Company Name: `Aayam Sustainable Energy Private Limited`
   - GSTIN: `33ABDCA8409J1ZO`
   - Quotation Prefix: `ASE-Q`
   - Check: "Set as default company"
   - Click: "Add Company" ✅

2. **Add Second Company (Tech Solutions)**
   - Company Name: `Tech Solutions Ltd`
   - GSTIN: `33TECH1234567890`
   - Quotation Prefix: `TS-Q`
   - Don't check "Set as default"
   - Click: "Add Company" ✅

3. **Generate Quotation from Aayam**
   - Go to "Create Quotation"
   - Select Company: "Aayam Sustainable Energy Private Limited"
   - Quotation Number will show: `ASE-Q-001-25-26`
   - Fill details and generate

4. **Generate Quotation from Tech Solutions**
   - Go to "Create Quotation"
   - Select Company: "Tech Solutions Ltd"
   - Quotation Number will show: `TS-Q-001-25-26`
   - Fill details and generate

## 💡 Key Points

✅ **Company Selection is Required**
- Every quotation must be generated from a selected company
- Dropdown shows all your companies

✅ **Automatic Quotation Prefix**
- Each company has its own prefix
- Number increments automatically per financial year
- ASE-Q: ASE-Q-001-25-26, ASE-Q-002-25-26, ...
- TS-Q: TS-Q-001-25-26, TS-Q-002-25-26, ...

✅ **Logo Management**
- Upload company logo when creating company
- Logo appears on PDF quotations
- Can update logo later in Manage tab

✅ **Default Company**
- Used when page first loads
- Can be changed anytime
- One company must always be default

## ⚠️ Important Notes

1. **Minimum 1 Company**: You must have at least one company saved
2. **Unique Company Names**: Each company must have a unique name
3. **GSTIN Required**: GST number is mandatory for each company
4. **Prefix Guidance**: Use meaningful prefixes:
   - `ASE-Q` for Aayam
   - `TS-Q` for Tech Solutions
   - `IND-Q` for India branch
   - `USA-Q` for USA operations

## 🆘 Troubleshooting

**Q: Dropdown shows "No companies configured"**
- A: Go to Company Settings → Add New Company and add at least one

**Q: Quotation number prefix is wrong**
- A: Make sure you selected the correct company from the dropdown

**Q: Logo doesn't show on PDF**
- A: Try uploading again, check file format (PNG/JPG/JPEG)

**Q: Can't delete a company**
- A: You need at least one company. Create another one first, then delete.

**Q: Changed company but quotation didn't update**
- A: Reload the page or switch to Create Quotation tab again

## 📞 Need Help?

Refer to: `MULTIPLE_COMPANIES_GUIDE.md` for detailed documentation
