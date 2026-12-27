# slug: (group, title, level, lesson, [(question, [options], correct_index, why)])
P, A, N = "Phishing Lab", "Cyber Academy", "Network Lab"
Q = {
"phishing": (P,"Spot the phish","Beginner","All messages here are fictional. Check the sender, the link and the pressure used.",[
 ("From: security@paypa1-support.example. “Your account closes in 1 hour. Verify now.”",["Safe","Phishing"],1,"The name imitates a brand with a digit 1, and the message rushes you."),
 ("Which address belongs to the site university.example?",["university.example.login-check.example","portal.university.example","university-example.example"],1,"Read the domain from the right: only the second ends in .university.example."),
 ("A “manager” messages from a new number asking for gift cards urgently.",["Buy them quickly","Confirm using a known number"],1,"Urgency plus an unusual request is social engineering."),
 ("Your library emails a due-date reminder with no link or attachment, matching a book you borrowed.",["Likely legitimate","Certainly phishing"],0,"It is expected and asks for nothing sensitive.")]),
"basics": (A,"Cybersecurity Fundamentals","Beginner","Security protects confidentiality (who can read), integrity (who can change) and availability (whether it works).",[
 ("Ransomware locking your files mainly attacks…",["Availability","Confidentiality only"],0,"You can no longer use the data.")]),
"passwords": (A,"Password Security","Beginner","Long, unique passwords stop one leak from opening other accounts. A password manager remembers them.",[
 ("Which is strongest?",["P@ss1!","A long random passphrase","Your birth date"],1,"Length and randomness matter most.")]),
"social": (A,"Social Engineering Awareness","Beginner","Attackers use urgency, authority and curiosity. Pause and verify through another channel.",[
 ("A caller from “IT” asks for your one-time code. You…",["Share it","Refuse and contact IT yourself"],1,"Real support does not need your code.")]),
"linux": (A,"Linux Fundamentals","Beginner","ls lists files, cd changes folder, chmod sets permissions, sudo runs a command with higher rights.",[
 ("Which command changes file permissions?",["ls","chmod","cd"],1,"chmod means change mode.")]),
"web": (A,"Web Security","Intermediate","Never trust input. Parameterised queries stop SQL injection, and output escaping limits cross-site scripting.",[
 ("The best defence against SQL injection is…",["Hiding errors","Parameterised queries"],1,"Data is kept separate from the command.")]),
"cloud": (A,"Cloud Security Basics","Beginner","The provider secures its infrastructure; you still secure your data, accounts and settings.",[
 ("Who must stop your storage bucket being public by mistake?",["You","Only the provider"],0,"Configuration is the customer’s responsibility.")]),
"network": (A,"Network Security","Intermediate","Firewalls filter traffic by rules. Allow only what is needed and deny the rest.",[
 ("A safe default rule for incoming traffic is…",["Allow all","Deny all, then allow what is needed"],1,"This reduces exposure.")]),
"ethics": (A,"Ethical Hacking Fundamentals","Beginner","Testing is legal only with written permission and an agreed scope.",[
 ("You found a site that looks weak. You may scan it…",["Any time","Only with the owner’s authorisation"],1,"Permission comes first.")]),
"subnetting": (N,"IP addressing and subnets","Beginner","A /24 keeps 24 bits for the network, leaving 8 for hosts: 256 addresses, 254 usable.",[
 ("Usable hosts in a /26?",["64","62","30"],1,"6 host bits: 64 addresses minus 2."),
 ("Which address is private?",["8.8.8.8","192.168.1.10"],1,"192.168.0.0/16 is reserved for private networks.")]),
"vlan": (N,"VLANs and firewalls","Intermediate","VLANs split one switch into separate networks. A router or layer 3 switch connects them, with rules.",[
 ("Where should guest Wi-Fi go?",["The same VLAN as servers","Its own restricted VLAN"],1,"Separation limits what a guest device can reach.")]),
}
