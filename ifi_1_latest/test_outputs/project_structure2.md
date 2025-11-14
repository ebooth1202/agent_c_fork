# VelociRater (IFM.VR) - Primary Source Code Structure

**Generated:** Wednesday November 12, 2025 11:51 AM EST  
**Source:** `//project/ifi/source-code/Primary Source Code/WebSystems_VelociRater/`

---

## 📋 Overview

This document provides a complete file structure representation of the VelociRater web application source code. The solution consists of multiple .NET projects including common libraries, validation frameworks, feature flags, and the main web application.

---

## 🗂️ Solution Structure

```
WebSystems_VelociRater/
├── .gitignore
├── .tfignore
├── IFM.VR.sln                                  # Main Visual Studio Solution
├── IFM.VR.v11.suo.r4321
├── IFM.VR.v11.suo.r4329
├── NuGet.Config
├── README.md
├── WebEssentials2015-Settings.json
│
├── IFM.Common.InputValidation/                 # Input validation library (C#)
│   ├── Properties/
│   ├── CommonValidations.cs
│   ├── IFM.Common.InputValidation.csproj
│   ├── InputHelpers.cs
│   └── ReadMe.txt
│
├── IFM.PrimativeExtensions/                    # Primitive type extensions (VB)
│   ├── My Project/
│   ├── Converter.vb
│   ├── IFM.PrimativeExtensions.vbproj
│   ├── IFMExtensions.vb
│   └── ReadMe.txt
│
├── IFM.VR.Common/                              # Common VR functionality (VB)
│   ├── ApplicantSearch/
│   ├── Helpers/
│   │   ├── AllLines/
│   │   ├── BOP/
│   │   ├── CAP/
│   │   ├── CGL/
│   │   ├── CL/
│   │   ├── CPP/
│   │   ├── CPR/
│   │   ├── DFR/
│   │   ├── Endorsements/
│   │   ├── FARM/
│   │   ├── HOM/
│   │   ├── MultiState/
│   │   ├── PPA/
│   │   └── WCP/
│   ├── IRPMData/
│   ├── My Project/
│   ├── PrintHistories/
│   ├── Properties/
│   ├── QuoteSave/
│   ├── QuoteSearch/
│   ├── Scripts/
│   ├── ThirdPartyReporting/
│   ├── UWQuestions/
│   │   └── LOB/
│   ├── Workflow/
│   ├── app.config
│   ├── IFM.VR.Common.vbproj
│   ├── ListLibrary.vb
│   ├── packages.config
│   ├── VRFeatures.vb
│   └── WaterCraftOperatorHelper.vb
│
├── IFM.VR.Configuration/                       # Configuration management (C#)
│   ├── Extensions/
│   └── IFM.VR.Configuration.csproj
│
├── IFM.VR.Flags/                               # Feature flag system (C#)
│   ├── App/
│   ├── LOB/
│   ├── CompareFlag.cs
│   ├── Fluent.cs
│   ├── IFeatureFlag.cs
│   ├── IFM.VR.Flags.csproj
│   ├── ListFlag.cs
│   └── VersionByDateFlag.cs
│
├── IFM.VR.Validation/                          # Validation library (C#)
│   ├── ObjectValidation/
│   │   ├── AllLines/
│   │   ├── CommLines/
│   │   │   └── LOB/
│   │   ├── FarmLines/
│   │   │   └── Buildings/
│   │   ├── PersLines/
│   │   │   └── LOB/
│   │   └── Umbrella/
│   ├── Properties/
│   ├── Scripts/
│   ├── IFM.VR.Validation.csproj
│   ├── libman.json
│   ├── packages.config
│   ├── ValidationBreadCrum.cs
│   ├── VRGeneralValidations.cs
│   ├── Web.config
│   ├── web.config.profile.backup
│   ├── web.config.profile.backup1
│   ├── web.config.profile.backup2
│   ├── web.config.profile.backup3
│   ├── Web.Debug.config
│   └── Web.Release.config
│
├── IFM.VR.Web/                                 # Main web application (VB)
│   ├── App_Start/
│   ├── App_WebReferences/
│   │   └── CRS/
│   ├── ConfigFIles/
│   ├── Content/
│   │   └── webfonts/
│   ├── GenHandlers/
│   │   ├── VR_Comm/
│   │   └── VR_Pers/
│   ├── Helpers/
│   ├── images/
│   │   └── test/
│   ├── js/
│   │   ├── 3rdParty/
│   │   └── unitTests/
│   ├── My Project/
│   │   └── MyExtensions/
│   ├── Properties/
│   ├── Reports/
│   │   ├── CAP/
│   │   ├── DFR/
│   │   ├── FAR/
│   │   ├── HOM/
│   │   ├── PPA/
│   │   │   └── wkhtmltopdf/
│   │   └── wkhtmltopdf/
│   ├── Scripts/
│   ├── Src/
│   │   └── MyVr/
│   │       └── controls/
│   ├── styles/                                 # Multiple jQuery UI themes
│   │   ├── changes/
│   │   │   └── images/
│   │   ├── corpBilling/
│   │   │   └── images/
│   │   ├── corpEndorsement/
│   │   │   └── images/
│   │   ├── corpReadOnly/
│   │   │   └── images/
│   │   ├── corpSearchResults/
│   │   │   └── images/
│   │   ├── cupertino/
│   │   │   └── images/
│   │   ├── darkhive/
│   │   │   └── images/
│   │   ├── darkness/
│   │   │   └── images/
│   │   ├── flick/
│   │   │   └── images/
│   │   ├── green/
│   │   │   └── images/
│   │   ├── orange/
│   │   │   └── images/
│   │   ├── orange_shine/
│   │   │   └── images/
│   │   ├── overcast/
│   │   │   └── images/
│   │   ├── pepper/
│   │   │   └── images/
│   │   ├── redmond/
│   │   │   └── images/
│   │   ├── smoothness/
│   │   │   └── images/
│   │   ├── stpatty/
│   │   │   └── images/
│   │   └── vader/
│   │       └── images/
│   ├── User Controls/
│   │   ├── Application/
│   │   │   ├── CGL/
│   │   │   ├── DFR/
│   │   │   ├── FAR/
│   │   │   ├── FUPPUP/
│   │   │   ├── HOM/
│   │   │   └── PPA/
│   │   ├── Configuration/
│   │   │   └── PPA/
│   │   ├── Endorsements/
│   │   │   ├── Application/
│   │   │   ├── Billing/
│   │   │   └── CommonControls/
│   │   ├── InlandMarine/
│   │   ├── MyVelocirater/
│   │   ├── QuoteEdit/
│   │   │   ├── CGL/
│   │   │   ├── DFR/
│   │   │   ├── FAR/
│   │   │   ├── FUPPUP/
│   │   │   ├── HOM/
│   │   │   └── PPA/
│   │   ├── RV-Watercrafts/
│   │   └── VR Commercial/
│   │       ├── Application/
│   │       ├── Common/
│   │       └── Quote/
│   │
│   ├── CopyVrQuotes.aspx
│   ├── CopyVrQuotes.aspx.designer.vb
│   ├── CopyVrQuotes.aspx.vb
│   ├── Deployment Notes.txt
│   ├── diaAppSettings.config
│   ├── DiamondStaticData.xml
│   ├── DiamondStaticData_Overrides_Company2.xml
│   ├── DiamondStaticData_Overrides_IL.xml
│   ├── DiamondStaticData_Overrides_IL_Company2.xml
│   ├── DiamondStaticData_Overrides_IN.xml
│   ├── DiamondStaticData_Overrides_IN_Company2.xml
│   ├── DiamondStaticData_Overrides_KY.xml
│   ├── DiamondStaticData_Overrides_KY_Company2.xml
│   ├── DiamondStaticData_Overrides_OH.xml
│   ├── DiamondStaticData_Overrides_OH_Company2.xml
│   ├── diaServiceModelBehaviors.config
│   ├── diaServiceModelBindings.config
│   ├── diaServiceModelClient.config
│   ├── diaServiceModelExtensions.config
│   ├── EnterpriseLibraryConfiguration.config
│   ├── favicon_VR.ico
│   ├── Global.asax
│   ├── Global.asax.vb
│   ├── IFM.VR.Web.vbproj
│   ├── jsUnitTestPage.aspx
│   ├── jsUnitTestPage.aspx.designer.vb
│   ├── jsUnitTestPage.aspx.vb
│   ├── MyVelocirater.aspx
│   ├── MyVelocirater.aspx.designer.vb
│   ├── MyVelocirater.aspx.vb
│   ├── MyVelocirater2.aspx
│   ├── MyVelocirater2.aspx.designer.vb
│   ├── MyVelocirater2.aspx.vb
│   ├── MyVR.aspx
│   ├── MyVR.aspx.designer.vb
│   ├── MyVR.aspx.vb
│   ├── MyVr.Master
│   ├── MyVr.Master.designer.vb
│   ├── MyVr.Master.vb
│   ├── packages.config
│   ├── PF_ContractorEquipment.aspx
│   ├── PF_ContractorEquipment.aspx.designer.vb
│   ├── PF_ContractorEquipment.aspx.vb
│   ├── ServiceProvider.vb
│   ├── test.vb
│   ├── testpopup.aspx
│   ├── testpopup.aspx.designer.vb
│   ├── testpopup.aspx.vb
│   ├── VehicleData.aspx
│   ├── VehicleData.aspx.designer.vb
│   ├── VehicleData.aspx.vb
│   ├── VelociRater.Master
│   ├── VelociRater.Master.designer.vb
│   ├── VelociRater.Master.vb
│   ├── VR3360ValueReturn.aspx
│   ├── VR3360ValueReturn.aspx.designer.vb
│   ├── VR3360ValueReturn.aspx.vb
│   ├── VR3Auto.aspx
│   ├── VR3Auto.aspx.designer.vb
│   ├── VR3Auto.aspx.vb
│   ├── VR3Auto_UserDefaultCoverages.aspx
│   ├── VR3Auto_UserDefaultCoverages.aspx.designer.vb
│   ├── VR3Auto_UserDefaultCoverages.aspx.vb
│   ├── VR3AutoApp.aspx
│   ├── VR3AutoApp.aspx.designer.vb
│   ├── VR3AutoApp.aspx.vb
│   ├── VR3Bop.aspx
│   ├── VR3Bop.aspx.designer.vb
│   ├── VR3Bop.aspx.vb
│   ├── VR3BopApp.aspx
│   ├── VR3BopApp.aspx.designer.vb
│   ├── VR3BopApp.aspx.vb
│   ├── VR3CAPApp.aspx
│   ├── VR3CAPApp.aspx.designer.vb
│   ├── VR3CAPApp.aspx.vb
│   ├── VR3CAPQuote.aspx
│   ├── VR3CAPQuote.aspx.designer.vb
│   ├── VR3CAPQuote.aspx.vb
│   ├── VR3Cgl.aspx
│   ├── VR3Cgl.aspx.designer.vb
│   ├── VR3Cgl.aspx.vb
│   ├── VR3CglApp.aspx
│   ├── VR3CglApp.aspx.designer.vb
│   ├── VR3CglApp.aspx.vb
│   ├── VR3Cpp.aspx
│   ├── VR3Cpp.aspx.designer.vb
│   ├── VR3Cpp.aspx.vb
│   ├── VR3CppApp.aspx
│   ├── VR3CppApp.aspx.designer.vb
│   ├── VR3CppApp.aspx.vb
│   ├── VR3CPR.aspx
│   ├── VR3CPR.aspx.designer.vb
│   ├── VR3CPR.aspx.vb
│   ├── VR3CPRApp.aspx
│   ├── VR3CPRApp.aspx.designer.vb
│   ├── VR3CPRApp.aspx.vb
│   ├── VR3DwellingFire.aspx
│   ├── VR3DwellingFire.aspx.designer.vb
│   ├── VR3DwellingFire.aspx.vb
│   ├── VR3DwellingFireApp.aspx
│   ├── VR3DwellingFireApp.aspx.designer.vb
│   ├── VR3DwellingFireApp.aspx.vb
│   ├── VR3E2ValueReturn.aspx
│   ├── VR3E2ValueReturn.aspx.designer.vb
│   ├── VR3E2ValueReturn.aspx.vb
│   ├── VR3Farm.aspx
│   ├── VR3Farm.aspx.designer.vb
│   ├── VR3Farm.aspx.vb
│   ├── VR3FarmApp.aspx
│   ├── VR3FarmApp.aspx.designer.vb
│   ├── VR3FarmApp.aspx.vb
│   ├── VR3Finalization.aspx
│   ├── VR3Finalization.aspx.designer.vb
│   ├── VR3Finalization.aspx.vb
│   ├── VR3Home.aspx
│   ├── VR3Home.aspx.designer.vb
│   ├── VR3Home.aspx.vb
│   ├── VR3HomeApp.aspx
│   ├── VR3HomeApp.aspx.designer.vb
│   ├── VR3HomeApp.aspx.vb
│   ├── Vr3InvalidQuote.aspx
│   ├── Vr3InvalidQuote.aspx.designer.vb
│   ├── Vr3InvalidQuote.aspx.vb
│   ├── VR3Umbrella.aspx
│   ├── VR3Umbrella.aspx.designer.vb
│   ├── VR3Umbrella.aspx.vb
│   ├── VR3UmbrellaApp.aspx
│   ├── VR3UmbrellaApp.aspx.designer.vb
│   ├── VR3UmbrellaApp.aspx.vb
│   ├── VR3ViewAccord.aspx
│   ├── VR3ViewAccord.aspx.designer.vb
│   ├── VR3ViewAccord.aspx.vb
│   ├── VR3WCP.aspx
│   ├── VR3WCP.aspx.designer.vb
│   ├── VR3WCP.aspx.vb
│   ├── VR3WCPApp.aspx
│   ├── VR3WCPApp.aspx.designer.vb
│   ├── VR3WCPApp.aspx.vb
│   ├── VREBillingUpdate.aspx
│   ├── VREBillingUpdate.aspx.designer.vb
│   ├── VREBillingUpdate.aspx.vb
│   ├── VREBop.aspx
│   ├── VREBop.aspx.designer.vb
│   ├── VREBop.aspx.vb
│   ├── VRECpp.aspx
│   ├── VRECpp.aspx.designer.vb
│   ├── VRECpp.aspx.vb
│   ├── VREPolicyInfo.aspx
│   ├── VREPolicyInfo.aspx.designer.vb
│   ├── VREPolicyInfo.aspx.vb
│   ├── VRHelpMe.aspx
│   ├── VRHelpMe.aspx.designer.vb
│   ├── VRHelpMe.aspx.vb
│   ├── VRHomeTEST_MGB.aspx
│   ├── VRHomeTEST_MGB.aspx.designer.vb
│   ├── VRHomeTEST_MGB.aspx.vb
│   ├── VRTest_TPR.aspx
│   ├── VRTest_TPR.aspx.designer.vb
│   ├── VRTest_TPR.aspx.vb
│   ├── VRTest_UW.aspx
│   ├── VRTest_UW.aspx.vb
│   ├── Web.config
│   ├── Web.Debug.config
│   └── Web.Release.config
│
├── IFM.Web.Modules/                            # Web modules/middleware (C#)
│   ├── Properties/
│   ├── app.config
│   ├── DependencyInjectionModule.cs
│   ├── IFM.Web.Modules.csproj
│   └── packages.config
│
└── VrTests/                                    # Unit test project (C#)
    ├── IFM Primative/
    ├── IFM_VR_Validation/
    │   └── ObjectValidation/
    │       ├── AllLines/
    │       ├── Farm/
    │       └── PersLines/
    ├── InputValidation/
    ├── Properties/
    ├── Scripts/
    ├── VR Common/
    │   ├── Helpers/
    │   └── UWQuestions/
    ├── App.config
    ├── packages.config
    ├── UWQuestions.json
    ├── VRQQLibBase.cs
    ├── VrTests.csproj
    ├── Web.Debug.config
    └── Web.Release.config
```

---

## 📊 Project Summary

| Project | Language | Purpose |
|---------|----------|---------|
| **IFM.Common.InputValidation** | C# | Common input validation utilities |
| **IFM.PrimativeExtensions** | VB.NET | Extension methods for primitive types |
| **IFM.VR.Common** | VB.NET | Shared business logic and helpers for all LOBs |
| **IFM.VR.Configuration** | C# | Configuration management |
| **IFM.VR.Flags** | C# | Feature flag system |
| **IFM.VR.Validation** | C# | Object validation framework |
| **IFM.VR.Web** | VB.NET | Main web application (ASP.NET WebForms) |
| **IFM.Web.Modules** | C# | HTTP modules and middleware |
| **VrTests** | C# | Unit test suite |

---

## 🏢 Lines of Business (LOB) Supported

The application supports multiple insurance product lines:

- **AUTO** - Personal Auto
- **BOP** - Business Owners Policy
- **CAP** - Commercial Auto Policy
- **CGL** - Commercial General Liability
- **CPP** - Commercial Package Policy
- **CPR** - Commercial Property
- **DFR** - Dwelling Fire
- **FARM** - Farm & Ranch
- **HOM** - Homeowners
- **PPA** - Personal Property/Package
- **UMBRELLA** - Umbrella/Excess Liability
- **WCP** - Workers Compensation

---

## 🗃️ Key Technical Components

### Configuration Files
- Multiple `DiamondStaticData` XML files with state-specific overrides (IL, IN, KY, OH)
- WCF service configuration split across multiple files
- Enterprise Library configuration

### UI Themes
The application includes 16 different jQuery UI themes for various contexts and user roles.

### Web Forms Pattern
ASP.NET pages follow the standard three-file pattern:
- `.aspx` - Markup
- `.aspx.designer.vb` - Auto-generated designer code
- `.aspx.vb` - Code-behind

### User Controls
Extensive use of reusable user controls organized by:
- Application flow
- Quote editing
- Endorsements
- Configuration
- Commercial/Personal lines

---

## 📝 Notes

- Mixed language solution: VB.NET (web app, common library) and C# (validation, flags, modules)
- Visual Studio 2015 era project (based on WebEssentials settings)
- Uses .NET Framework (Web.config, not appsettings.json)
- Test framework appears to be using MSTest/NUnit (based on VrTests structure)
- Source control: Both Git (`.gitignore`) and TFS (`.tfignore`) present

---

**End of Document**
