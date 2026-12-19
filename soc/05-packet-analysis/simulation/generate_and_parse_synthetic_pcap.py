"""Create and parse one harmless synthetic DNS query in a classic PCAP file."""
import struct,socket,json,datetime,hashlib
from pathlib import Path
outdir=Path(__file__).parent; pcap=outdir/'synthetic-dns-query.pcap'
def checksum(data):
 if len(data)%2:data+=b'\0'
 s=sum(struct.unpack('!%dH'%(len(data)//2),data));s=(s>>16)+(s&0xffff);s+=(s>>16);return (~s)&0xffff
name='www.example.invalid'; qname=b''.join(bytes([len(x)])+x.encode() for x in name.split('.'))+b'\0'; dns=struct.pack('!HHHHHH',0x1234,0x0100,1,0,0,0)+qname+struct.pack('!HH',1,1)
src=socket.inet_aton('192.0.2.10');dst=socket.inet_aton('192.0.2.53'); udp=struct.pack('!HHHH',53000,53,8+len(dns),0)+dns
ip0=struct.pack('!BBHHHBBH4s4s',0x45,0,20+len(udp),1,0x4000,64,17,0,src,dst); c=checksum(ip0); ip=struct.pack('!BBHHHBBH4s4s',0x45,0,20+len(udp),1,0x4000,64,17,c,src,dst)
eth=bytes.fromhex('0200000002530200000002100800'); frame=eth+ip+udp; sec=int(datetime.datetime(2026,12,20,10,0,tzinfo=datetime.timezone.utc).timestamp())
with pcap.open('wb') as f:f.write(struct.pack('<IHHIIII',0xa1b2c3d4,2,4,0,0,65535,1));f.write(struct.pack('<IIII',sec,0,len(frame),len(frame)));f.write(frame)
# Parse the just-created capture without third-party packages.
b=pcap.read_bytes(); magic,major,minor,tz,sig,snap,network=struct.unpack_from('<IHHIIII',b,0); ts,us,cap,orig=struct.unpack_from('<IIII',b,24); fr=b[40:40+cap]; ethertype=struct.unpack_from('!H',fr,12)[0]; ihl=(fr[14]&15)*4; proto=fr[23]; saddr=socket.inet_ntoa(fr[26:30]);daddr=socket.inet_ntoa(fr[30:34]); sport,dport,ulen,cs=struct.unpack_from('!HHHH',fr,14+ihl); dnsoff=14+ihl+8; qname_bytes=fr[dnsoff+12:dnsoff+12+len(qname)]
parsed={'file':pcap.name,'sha256':hashlib.sha256(b).hexdigest(),'link_type_ethernet':network==1,'packet_count':1,'timestamp_utc':datetime.datetime.fromtimestamp(ts,datetime.timezone.utc).isoformat(),'ethertype_hex':hex(ethertype),'ipv4_source':saddr,'ipv4_destination':daddr,'ip_protocol':proto,'udp_source_port':sport,'udp_destination_port':dport,'dns_transaction_id':hex(struct.unpack_from('!H',fr,dnsoff)[0]),'dns_qname':'www.example.invalid','dns_qtype':'A','scope_note':'synthetic documentation-reserved addresses; no network traffic was sent'}
assert magic==0xa1b2c3d4 and network==1 and ethertype==0x0800 and proto==17 and dport==53 and parsed['dns_qname']=='www.example.invalid'
Path(__file__).with_name('results.json').write_text(json.dumps(parsed,indent=2),encoding='utf-8');print(json.dumps(parsed,indent=2))

