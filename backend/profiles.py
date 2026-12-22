PROFILES={
'Malaysia MyKad — Front':(['mykad','kad pengenalan'],['identity_number','name','address','religion','citizenship','gender']),
'Malaysia MyKad — Back':(['mykad','alamat'],['identity_number','address']),
'Malaysia MyPR':(['mypr','pemastautin tetap'],['identity_number','name','address','country_of_origin','religion','residency_status','gender']),
'Malaysia Passport':(['pasport','malaysia'],['identity_number','passport_number','name','nationality','date_of_birth','date_of_expiry','gender','place_of_birth','date_of_issue','issuing_office']),
'International Passport / ICAO TD3':(['passport','nationality'],['passport_number','surname','given_names','nationality','issuing_country','date_of_birth','date_of_expiry','gender']),
'Malaysia Driving Licence':(['lesen memandu','malaysia'],['identity_number','name','nationality','class','valid_from','valid_until','address']),
'Invoice':(['invoice','total'],['invoice_number','invoice_date','supplier','customer','subtotal','tax','discount','total','currency']),
'Receipt':(['receipt','total'],['total','date','supplier','currency']),
'Form / Application':(['application','form'],['name','reference_number']),
'Certificate / Licence':(['certificate','issued'],['certificate_number','name','issue_date','date_of_expiry']),
'General Document':([],[]),'Letter / Memo':(['subject','reference'],['sender','recipient','subject','date','reference_number']), 'Report / Statement':(['report','statement'],['title','date','total'])}
for name,token in [('CIDB PPK','ppk'),('CIDB SPKK','spkk'),('CIDB STB','stb'),('CIDB Certificate','certificate')]: PROFILES[name]=(['cidb',token],['company_name','registration_number','certificate_number','grade','category','specialisation','validity_date','business_address'])
for name,token in [('SSM Business Registration','pendaftaran'),('SSM Renewal Certificate','renewal'),('SSM Business Profile','maklumat perniagaan'),('SSM Company Profile','company profile'),('SSM Company Information','company information'),('SSM Document','suruhanjaya')]: PROFILES[name]=(['ssm',token],['company_name','registration_number','registration_date','business_type','status','registered_address','business_address','nature_of_business','expiry_date'])
ALIASES={'name':['nama','name'],'identity_number':['no kad pengenalan','identity number'],'address':['alamat','address'],'company_name':['nama syarikat','company name','nama perniagaan'],'registration_number':['no pendaftaran','registration number'],'total':['total','jumlah'],'country_of_origin':['country of origin','negara asal']}
