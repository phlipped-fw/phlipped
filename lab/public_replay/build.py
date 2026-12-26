# otrf apt29 sysmon eid1 -> validate.py wire events (expect null). usage: build.py <dir with d1/ d2/ unzipped> <out.jsonl>
import json,glob,sys
from xml.sax.saxutils import escape
D=sys.argv[1]; out=open(sys.argv[2],'w'); n=0
FIELDS=['UtcTime','ProcessGuid','ProcessId','Image','CommandLine','CurrentDirectory','User','IntegrityLevel','ParentProcessGuid','ParentProcessId','ParentImage','ParentCommandLine']
for f in sorted(glob.glob(D+'/d*/*.json')):
    for l in open(f):
        try: d=json.loads(l)
        except Exception: continue
        if d.get('EventID')!=1 or 'Sysmon' not in str(d.get('SourceName','')): continue
        data=''.join(f"<Data Name='{k}'>{escape(str(d.get(k,'')),{chr(39):'&apos;'})}</Data>" for k in FIELDS)
        xml=("<Event xmlns='http://schemas.microsoft.com/win/2004/08/events/event'><System><Provider Name='Microsoft-Windows-Sysmon' Guid='{5770385f-c22a-43e0-bf4c-06f5698ffbd9}'/>"
             f"<EventID>1</EventID><Version>5</Version><Level>4</Level><Task>1</Task><Opcode>0</Opcode><Keywords>0x8000000000000000</Keywords><TimeCreated SystemTime='{escape(str(d.get('@timestamp','')))}'/>"
             f"<EventRecordID>{d.get('RecordNumber',0)}</EventRecordID><Execution ProcessID='1' ThreadID='1'/><Channel>Microsoft-Windows-Sysmon/Operational</Channel><Computer>{escape(str(d.get('Hostname','')))}</Computer><Security UserID='S-1-5-18'/></System><EventData>{data}</EventData></Event>")
        out.write(json.dumps({"expect":None,"src":f.split('/')[-1][:24],"rec":d.get('RecordNumber'),"event":{"Message":"Process Create","Event":xml}})+'\n'); n+=1
print(n)
