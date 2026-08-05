import subprocess, re

#ip_command = "/sbin/ip -o -f inet addr"
ip_command = r"ip -o -f inet addr | grep -v '127.0\|docker0\|br-\|veth'"

ip_match = re.compile(r"[0-9]*:\s*(\S*)\s*inet\s*([0-9.]*)")

def run_ip(cmd):
	#args = shlex.split(cmd)
	result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
	oput = result.stdout

	ips = ip_match.findall(oput)

	ret = set()

	for ip in ips:
		try:
			ret.add(ip[0] + ": " + ip[1])
		except:
			pass

	return sorted(ret)

def get_ip_info():
	return run_ip(ip_command)

def get_text():
	return get_ip_info()

if __name__ == "__main__":
	print(get_ip_info())

