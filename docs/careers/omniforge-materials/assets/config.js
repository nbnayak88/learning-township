// OmniForge Materials career site: single configuration block.
// Change the SmartRecruiters company code, brand name, base URL or languages here only.
// OmniForge Materials is a fictional (synthetic) company used for SuccessLabs Academy case work.

export const CONFIG = {
  brand: {
    name: 'OmniForge Materials',
    short: 'OmniForge',
    synthetic: true,
    contactCareers: 'careers@omniforge.example',
    contactAccommodations: 'accessibility@omniforge.example',
    contactPrivacy: 'privacy@omniforge.example',
    contactReport: 'report-fraud@omniforge.example'
  },
  sr: {
    company: 'SFCPART002968',
    api: 'https://api.smartrecruiters.com',
    jobsHost: 'https://jobs.smartrecruiters.com',
    pageSize: 100,
    maxPages: 5,
    cacheMinutes: 10
  },
  site: {
    baseUrl: 'https://nbnayak88.github.io/learning-township/careers/omniforge-materials/'
  },
  utm: { utm_source: 'omniforge-careers-site', utm_medium: 'owned', utm_campaign: 'careers' },
  languages: [
    { code: 'en', label: 'English', dir: 'ltr' },
    { code: 'es', label: 'Español', dir: 'ltr' },
    { code: 'hi', label: 'हिन्दी', dir: 'ltr' },
    { code: 'ar', label: 'العربية', dir: 'rtl' }
  ],
  // The original SmartRecruiters Job Widget settings, kept as the automatic fallback.
  widget: {
    company_code: 'SFCPART002968',
    departments_field_id: null,
    jobAdType: 'PUBLIC',
    api_url: 'https://www.smartrecruiters.com',
    custom_css_url: 'https://static.smartrecruiters.com/job-widget/1.8.10/css/smart_widget.css',
    job_ad_url: 'https://jobs.smartrecruiters.com',
    bg_color_even_row: '#e7e3dc',
    bg_color_headers: '#14181b',
    bg_color_links: '#e8590c',
    bg_color_odd_row: '#faf8f5',
    bg_color_widget: '#ffffff',
    txt_color_headers: '#ffffff',
    txt_color_job: '#14181b',
    auto_height: 'auto',
    auto_width: 'auto',
    job_title: 'true',
    location: 'true',
    type_of_employment: 'true',
    department: 'true',
    published_since: 'true',
    remove_headers: 'false',
    add_search: 'true',
    script: 'https://static.smartrecruiters.com/job-widget/1.8.10/script/smart_widget.js'
  }
};

// Royalty-free photography from Unsplash (Unsplash License: free for commercial use, no attribution
// required; credited anyway on the Accessibility and Credits page). Only non-Unsplash+ photos are used.
const U = 'https://unsplash.com/photos/';
export const IMAGES = {
  hero:        { id: 'photo-1735672090041-b0f65ba799da', by: 'Naveen Ketterer', page: U + 'an-aerial-view-of-a-factory-with-mountains-in-the-background-EasOqn0HSXA', alt: 'Aerial view of a cement plant with mountains behind it' },
  cementRiver: { id: 'photo-1666219462105-2909c2d72d01', by: 'Chris Linnett', page: U + 'a-large-factory-building-next-to-a-body-of-water-EeqxbxILScA', alt: 'Cement plant on the bank of a river' },
  cementSilo:  { id: 'photo-1785282160542-da16558772b8', by: 'Joseph Prospere', page: U + 'a-concrete-plant-with-a-yellow-silo-and-conveyor-belts-0_aQjFxLgbY', alt: 'Concrete plant with a yellow silo and conveyor belts' },
  cementTrucks:{ id: 'photo-1785282160507-d4014b7fdfa7', by: 'Joseph Prospere', page: U + 'a-yellow-industrial-plant-with-trucks-framed-by-green-trees-uhDu2wiGRB0', alt: 'Yellow industrial plant with trucks framed by green trees' },
  cementTower: { id: 'photo-1624484582400-3b947099da49', by: 'Bruno Miguel', page: U + 'white-and-orange-tower-under-cloudy-sky-during-daytime-w2POsL0NOmo', alt: 'White and orange industrial tower under a cloudy sky' },
  cementPalms: { id: 'photo-1777734795506-f402d2496d0e', by: 'janilson furtado', page: U + 'industrial-cement-plant-with-palm-trees-under-cloudy-sky-tBUnGJncEkU', alt: 'Cement plant with palm trees under a cloudy sky' },
  interior:    { id: 'photo-1496247749665-49cf5b1022e9', by: 'Ant Rozetsky', page: U + 'interior-of-large-industrial-factory-SLIFI67jv5k', alt: 'Interior of a large industrial plant' },
  mineExcav:   { id: 'photo-1523848309072-c199db53f137', by: 'Dominik Vanyi', page: U + 'photography-of-excavators-at-mining-area-Mk2ls9UBO2E', alt: 'Excavators working in a mining area' },
  openPit:     { id: 'photo-1680463990599-9d318aaecf71', by: 'Abdul Basit', page: U + 'a-yellow-excavator-in-a-large-open-pit-1O_HNWeY0O4', alt: 'Yellow excavator in a large open pit' },
  haulTruck:   { id: 'photo-1622645636770-11fbf0611463', by: 'omid roshan', page: U + 'caterpillar-haul-truck-in-rocky-quarry-Evss0Whf5OI', alt: 'Haul truck driving on a dusty quarry road' },
  quarryLoad:  { id: 'photo-1711012604128-8339024a3e12', by: 'Mukovhe Mavhungu', page: U + 'excavator-loading-dump-truck-in-quarry-7QAbQrQ2Iog', alt: 'Excavator loading a dump truck in a rocky quarry' },
  mineRocky:   { id: 'photo-1587919968590-fbc98cea6c9a', by: 'Artyom Korshunov', page: U + 'yellow-and-white-excavator-on-rocky-mountain-during-daytime-NWByxwVN-J0', alt: 'Excavator on a rocky mountain slope' },
  fleet:       { id: 'photo-1653202293335-92f6ace9943f', by: 'omid roshan', page: U + 'a-row-of-large-yellow-trucks-parked-next-to-each-other-7Nn346qEzkg', alt: 'Row of large yellow trucks parked side by side' },
  orangeTruck: { id: 'photo-1719411321415-acfbe793c0aa', by: 'Team Kiesel', page: U + 'a-large-orange-truck-driving-down-a-dirt-road-mzEAjV141Ds', alt: 'Large orange truck on a dirt road' },
  bridge:      { id: 'photo-1780394799451-7b153196bf7e', by: 'Mota Ehdaei', page: U + 'a-large-concrete-bridge-structure-against-a-clear-sky-Me8Z63FUpaw', alt: 'Large concrete bridge structure against a clear sky' },
  crane:       { id: 'photo-1651672397008-01d088f4a9f6', by: 'Jandira Sonnendeck', page: U + 'a-large-construction-crane-at-a-construction-site-0DUxxHkRucs', alt: 'Large construction crane at a building site' },
  hardhat:     { id: 'photo-1768158988512-ad31657fe5b8', by: 'Richard Heinen', page: U + 'a-yellow-hard-hat-rests-on-a-wooden-pallet-cigfVTfU39I', alt: 'Yellow hard hat resting on a wooden pallet' },
  crew:        { id: 'photo-1775880303572-791fbbb73d32', by: 'Adhitya Sibikumar', page: U + 'construction-workers-in-hard-hats-near-a-building-9j0HxsTPBlk', alt: 'Workers in hard hats near a building' }
};

export function imgUrl(key, w = 1200) {
  const i = IMAGES[key];
  return `https://images.unsplash.com/${i.id}?auto=format&fit=crop&q=70&w=${w}`;
}
