import shlex, subprocess

smart_ctl_command = "/usr/sbin/smartctl -q silent -H -d sat"

disks = "/var/disks/front_tray/0", "/var/disks/front_tray/1", "/var/disks/front_tray/2", "/var/disks/front_tray/3", "/var/disks/front_tray/4"

def run_smartctl(cmd):
	args = shlex.split(cmd)
	retcode = subprocess.call(args)

	if (retcode & 1 != 0):
		return " "
	elif(retcode & 8 != 0):
		return "f"
	elif(retcode & 64 != 0):
		return "F"
	elif(retcode == 0):
		return "O"
	else:
		return "X"

def get_smart_info():
	cmd = r"for i in $(lsscsi -b | grep '6:\|7:\|8:\|9:\|10:' | awk '{print $1$2}' | sed 's/\[//' | sed 's/]/|/' | sed 's/:0:0:0//'); do echo $i; done;"
	proc = subprocess.Popen(cmd, shell=True, stdout=subprocess.PIPE, text=True)

	ret = "Disks: ["
	disks = {
		'6': None,
		'7': None,
		'8': None,
		'9': None,
		'10': None
	}

	for line in proc.stdout:
		if line:
			s = line.split("|")
			if len(s) >= 2:
				disks[s[0]] = s[1].rstrip()

	for key in disks:
		disk = disks[key]
		if disk:
			cmd = smart_ctl_command + " " + disk
			ret += run_smartctl(cmd)
		else:
			ret += "_"

	return ret + "]"

def get_text():
	return [get_smart_info()]

if __name__ == "__main__":
	print(get_smart_info())

