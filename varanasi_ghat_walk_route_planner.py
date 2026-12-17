"""Varanasi ghat walk planner."""
GHATS=[("Assi Ghat",0.0,"morning yoga & cafes"),("Tulsi Ghat",0.6,"Tulsidas house"),
("Kedar Ghat",1.4,"south-Indian temple"),("Harishchandra Ghat",2.2,"cremation ghat - be respectful"),
("Dashashwamedh Ghat",3.4,"evening Ganga aarti 7 PM"),("Manikarnika Ghat",4.1,"main cremation ghat"),
("Panchganga Ghat",5.2,"five rivers legend"),("Raj Ghat",6.8,"bridge & quiet end")]
def walk_time(km,pace=4.0): return km/pace*60
def main():
    print("Assi -> Raj Ghat riverside walk")
    for name,km,note in GHATS:
        print(f"  {km:>4.1f} km  {name:<22} {note}")
    total=GHATS[-1][1]
    print(f"\nTotal {total} km, about {walk_time(total):.0f} min walking (plus stops)")
    print("Plan: sunrise boat Assi->Manikarnika, walk back, aarti at Dashashwamedh 6:30 PM reach.")
    print("Carry water; lanes behind ghats have famous kachori and lassi stops.")
if __name__=="__main__": main()
