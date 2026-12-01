// Generates data/sample-jobs.json: ILLUSTRATIVE roles shown only when no live SmartRecruiters postings load.
// Run: node _src/make-sample.mjs
import { writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const here = dirname(fileURLToPath(import.meta.url));
const about = '<p>OmniForge Materials produces cement, aggregates and mineral products for the infrastructure people rely on every day. We run plants, quarries and mine sites across several regions, and we put safety, craft and a lower-carbon future at the centre of how we work.</p><p>OmniForge Materials is a fictional company used for SuccessLabs Academy case work; this posting is an illustrative sample.</p>';
const J = (id, name, city, region, country, dept, fn, type, level, days, resp, quals, extra, o = {}) => ({
  id: String(id), name, refNumber: 'OFM-' + id, releasedDate: new Date(Date.UTC(2026, 10, 30 - days)).toISOString(),
  location: { city, region, country, remote: !!o.remote },
  department: { label: dept }, function: { label: fn }, typeOfEmployment: { label: type }, experienceLevel: { label: level },
  illustrative: true,
  sections: {
    companyDescription: { title: 'Company Description', text: about },
    jobDescription: { title: 'Job Description', text: `<p>${o.intro}</p><ul>${resp.map((r) => `<li>${r}</li>`).join('')}</ul>` },
    qualifications: { title: 'Qualifications', text: `<ul>${quals.map((r) => `<li>${r}</li>`).join('')}</ul>` },
    additionalInformation: { title: 'Additional Information', text: `<p>${extra}</p>` }
  }
});
const std = 'We welcome applications from everyone and provide adjustments on request. Relocation and site induction support are available where the role needs them.';
const jobs = [
  J(1001, 'Kiln Process Engineer', 'Chittorgarh', 'Rajasthan', 'in', 'Cement Operations', 'Process Engineering', 'Permanent', 'Mid-Senior Level', 2,
    ['Optimise kiln, preheater and cooler performance to lift output and cut fuel use', 'Lead root-cause reviews of upsets, build-ups and quality deviations', 'Trial alternative fuels with the sustainability team', 'Coach control-room operators on stable kiln practice'],
    ['Degree in chemical, mechanical or process engineering', '4+ years in cement or a comparable pyroprocessing plant', 'Strong grasp of clinker chemistry and heat balance', 'Comfortable with DCS trends and data analysis'], std, { intro: 'Join the production team at our integrated cement plant and help keep the kiln stable, efficient and safe.' }),
  J(1002, 'Control Room Operator (Rotating Shifts)', 'Chittorgarh', 'Rajasthan', 'in', 'Cement Operations', 'Production', 'Permanent', 'Associate', 5,
    ['Run the kiln, raw mill and cement mill from the central control room', 'Respond to alarms using standard operating procedures', 'Hand over shifts clearly and record events', 'Support permit-to-work and lock-out routines'],
    ['Diploma or degree in a technical discipline', '2+ years of plant control-room or process-operator experience', 'Calm decision-making under pressure', 'Willingness to work a rotating shift roster'], std, { intro: 'Be the steady hand behind the plant: this shift-based role runs core cement operations safely around the clock.' }),
  J(1003, 'Mine Planning Engineer', 'Karratha', 'Western Australia', 'au', 'Mining', 'Mine Planning', 'Permanent', 'Mid-Senior Level', 3,
    ['Build short- and long-range pit designs and schedules', 'Reconcile planned versus actual tonnes and grade', 'Work with geology and drill-and-blast on pit optimisation', 'Report plan performance to site leadership'],
    ['Degree in mining engineering', '3+ years in open-pit mine planning', 'Experience with industry planning software', 'Clear, practical communication'], 'Fly-in fly-out roster (two weeks on, one week off) with company flights from regional hubs. ' + std, { intro: 'Shape how we mine: you will turn geology and equipment into plans that are safe, efficient and profitable.' }),
  J(1004, 'Drill and Blast Supervisor', 'Kalgoorlie', 'Western Australia', 'au', 'Mining', 'Drill and Blast', 'Permanent', 'Mid-Senior Level', 7,
    ['Lead drill and blast crews to the monthly plan', 'Enforce explosives handling and exclusion-zone controls', 'Review fragmentation results and adjust designs', 'Mentor and develop crew members'],
    ['Current blasting licence and recognised explosives training', '5+ years in surface drill and blast', 'Proven safety leadership', 'Ability to work on a fly-in fly-out roster'], 'Rotation roster. ' + std, { intro: 'Lead a skilled crew in one of the most safety-critical jobs on any mine site.' }),
  J(1005, 'Haul Truck Operator', 'Rustenburg', 'North West', 'za', 'Mining', 'Mobile Equipment', 'Permanent', 'Entry Level', 4,
    ['Operate haul trucks on a shift roster following site traffic rules', 'Carry out pre-start checks and report defects', 'Communicate with dispatch and shovel operators', 'Keep haul roads and loading areas clear and safe'],
    ['Valid heavy-vehicle licence and site competency or willingness to train', 'Previous truck operation is an advantage', 'Strong safety habits', 'Fit for shift work'], 'Full induction and paid on-the-job training. ' + std, { intro: 'Keep the pit moving safely: you will move ore and waste on a rotating shift pattern.' }),
  J(1006, 'Mechanical Maintenance Planner', 'Jeddah', 'Makkah', 'sa', 'Maintenance', 'Maintenance Planning', 'Permanent', 'Mid-Senior Level', 9,
    ['Prepare work packages, parts lists and job plans for shutdowns and routine work', 'Analyse breakdown history to refine preventive tasks', 'Coordinate with operations on access windows', 'Keep the maintenance system data clean'],
    ['Degree or diploma in mechanical engineering', '4+ years of planning in a heavy process plant', 'Skilled with an enterprise maintenance system (SAP PM preferred)', 'Organised and detail-focused'], std, { intro: 'Plan the work that keeps crushers, mills and kilns reliable.' }),
  J(1007, 'Electrical Reliability Technician', 'Barcelona', 'Catalonia', 'es', 'Maintenance', 'Reliability', 'Permanent', 'Associate', 11,
    ['Carry out condition monitoring on motors, drives and switchgear', 'Diagnose faults and fix root causes', 'Support electrical isolation and permit-to-work', 'Log findings and improvement ideas'],
    ['Vocational or degree-level electrical qualification', '3+ years in an industrial plant', 'Knowledge of medium-voltage systems', 'Clear written reports'], std, { intro: 'Keep our drives and motors healthy through smart monitoring and hands-on diagnostics.' }),
  J(1008, 'HSE Advisor, Quarry Operations', 'Belo Horizonte', 'Minas Gerais', 'br', 'Health, Safety & Environment', 'HSE', 'Permanent', 'Mid-Senior Level', 6,
    ['Run site risk assessments, audits and toolbox talks', 'Lead incident investigations and share lessons', 'Track dust, noise and blast-vibration monitoring', 'Coach supervisors on field leadership'],
    ['Degree in safety, environment or a related field', '4+ years in quarry, mining or heavy industry', 'Strong investigation and coaching skills', 'Fluent Portuguese; working English'], std, { intro: 'Make every shift safer: you will partner with crews and supervisors on the ground.' }),
  J(1009, 'Decarbonisation Programme Manager', 'Madrid', 'Madrid', 'es', 'Sustainability', 'Programme Management', 'Permanent', 'Director', 1,
    ['Lead the portfolio of low-carbon projects: alternative fuels, clinker substitution and carbon capture pilots', 'Build business cases and track emission savings', 'Work with plants, finance and external partners', 'Report progress to the executive team'],
    ['10+ years in industrial transformation or energy projects', 'Track record delivering multi-site programmes', 'Understanding of carbon accounting', 'Influential stakeholder management'], 'Hybrid working with regular plant visits. ' + std, { intro: 'Drive our path to lower-carbon cement and aggregates.', remote: false }),
  J(1010, 'Logistics and Dispatch Coordinator', 'Santos', 'São Paulo', 'br', 'Supply Chain', 'Logistics', 'Permanent', 'Associate', 8,
    ['Schedule trucks, rail wagons and vessels across the port terminal', 'Track loading, weighbridge and delivery data', 'Resolve delays with carriers and customers', 'Maintain safe traffic flow in the terminal'],
    ['2+ years in bulk logistics, port or terminal operations', 'Comfortable with transport management systems', 'Problem solver who stays calm under pressure', 'Portuguese and English'], 'Includes rotating shifts. ' + std, { intro: 'Keep cement and aggregates moving through our port terminal on time.' }),
  J(1011, 'SAP S/4HANA Finance Analyst', 'Gurugram', 'Haryana', 'in', 'Finance', 'Finance Systems', 'Permanent', 'Mid-Senior Level', 10,
    ['Support month-end close and plant cost reporting in SAP S/4HANA', 'Improve controlling processes and master data quality', 'Work with business teams on requirements and testing', 'Document processes and controls'],
    ['Degree in finance, accounting or information systems', '3+ years of SAP FI/CO experience', 'Strong analytical skills', 'Good stakeholder communication'], 'Hybrid role based in our Gurugram office. ' + std, { intro: 'Bring clarity to plant economics through well-run finance systems.' }),
  J(1012, 'Technical Sales Engineer, Cement and Aggregates', 'Dubai', 'Dubai', 'ae', 'Commercial', 'Technical Sales', 'Permanent', 'Mid-Senior Level', 12,
    ['Advise contractors and precast customers on product selection', 'Visit sites to troubleshoot concrete performance', 'Prepare technical offers with the pricing team', 'Report customer insight to product development'],
    ['Degree in civil engineering or materials science', '4+ years in construction materials sales or technical service', 'Strong presentation skills', 'Valid driving licence'], std, { intro: 'Be the technical voice customers trust on construction sites.' }),
  J(1013, 'Graduate Engineer Programme 2027', 'Pune', 'Maharashtra', 'in', 'Early Careers', 'Graduate Programme', 'Permanent', 'Entry Level', 13,
    ['Rotate through plant operations, maintenance and projects over 24 months', 'Own a real improvement project from day one', 'Learn from a named mentor and site leaders', 'Present results to the leadership team'],
    ['Engineering degree completed by mid-2027', 'Curiosity about heavy industry', 'Strong teamwork and safety mindset', 'Willingness to relocate between sites'], 'Structured learning plan with technical and leadership modules. ' + std, { intro: 'Start your career where engineering meets the real world.' }),
  J(1014, 'Talent Acquisition Partner', 'Gurugram', 'Haryana', 'in', 'Human Resources', 'Talent Acquisition', 'Permanent', 'Mid-Senior Level', 14,
    ['Partner with plant and mine leaders to plan hiring', 'Run fair, structured recruiting in SmartRecruiters', 'Build talent pools for technical and shift roles', 'Improve candidate experience and diversity of slates'],
    ['3+ years of full-cycle recruiting, ideally in industrial sectors', 'Experience with an applicant tracking system', 'Excellent stakeholder and candidate communication', 'Data-driven mindset'], 'Hybrid role. ' + std, { intro: 'Help us find the people who build the world around us.', remote: false }),
  J(1015, 'Geotechnical Engineer', 'Santiago', 'Santiago Metropolitan', 'cl', 'Mining', 'Geotechnical Engineering', 'Permanent', 'Mid-Senior Level', 15,
    ['Assess slope stability in open-pit and quarry designs', 'Plan and review geotechnical monitoring', 'Advise on design changes and risk controls', 'Prepare technical reports for regulators'],
    ['Degree in geotechnical or civil engineering', '5+ years in mining or quarry geotechnics', 'Strong modelling skills', 'Spanish and English'], 'Regular site travel. ' + std, { intro: 'Protect people and operations by understanding how the ground behaves.' }),
  J(1016, 'Data and Automation Engineer (SCADA / IIoT)', 'Pune', 'Maharashtra', 'in', 'Digital & Technology', 'Automation', 'Permanent', 'Mid-Senior Level', 16,
    ['Integrate plant control systems with a central data platform', 'Build dashboards for kiln, mill and fleet performance', 'Secure and monitor industrial networks with the cyber team', 'Prototype AI-assisted anomaly detection'],
    ['Degree in automation, electronics or computer science', '4+ years with SCADA, PLC or DCS systems', 'Python or SQL for data work', 'Interest in industrial cybersecurity'], 'Hybrid with plant visits. ' + std, { intro: 'Connect the plant floor to the cloud and turn signals into decisions.' })
];
writeFileSync(join(here, '..', 'data', 'sample-jobs.json'), JSON.stringify({ illustrative: true, generated: '2026-12-01', jobs }, null, 1));
console.log('sample jobs:', jobs.length);
