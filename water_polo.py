import matplotlib.pyplot as plt


rapid=[
        ("2026-11-13" ,"Rapid" ,"P1",0),
        ("2026-11-13" ,"Rapid" ,"P2",1),
        ("2026-11-13" ,"Rapid" ,"P3",0),
        ("2026-11-13" ,"Rapid" ,"P4",0),
        ("2026-11-13" ,"Rapid" ,"P5",1),
        ("2026-11-13" ,"Rapid" ,"P6",0),
        ("2026-11-13" ,"Rapid" ,"P7",0),
        ("2026-11-13" ,"Rapid" ,"P8",1),
        ("2026-11-13" ,"Rapid" ,"P9",7),
        ("2026-11-13" ,"Rapid" ,"P10",2),
        ("2026-11-13" ,"Rapid" ,"P11",0),
        ("2026-11-13" ,"Rapid" ,"P12",1),
        ("2026-11-13" ,"Rapid" ,"P13",0),
        ("2026-11-13" ,"Rapid" ,"Surugiu Tudor",1),
        ("2026-11-13" ,"Rapid" ,"P15",0),
]

steaua=[
         ("2026-11-15" , "Steaua", "P1" , 0),
         ("2026-11-15" , "Steaua", "P2" , 1),
         ("2026-11-15" , "Steaua", "P3" , 0),
         ("2026-11-15" , "Steaua", "P4" , 2),                                                                                                  
         ("2026-11-15" , "Steaua", "P5" , 3),
         ("2026-11-15" , "Steaua", "P6" , 0),
         ("2026-11-15" , "Steaua", "P7" , 1),
         ("2026-11-15" , "Steaua", "P8" , 2),
         ("2026-11-15" , "Steaua", "P9" , 0),
         ("2026-11-15" , "Steaua", "P10" , 2),
         ("2026-11-15" , "Steaua", "P11" , 4),
         ("2026-11-15" , "Steaua", "P12" , 0),
         ("2026-11-15" , "Steaua", "P13" , 0),
         ("2026-11-15" , "Steaua", "Surugiu Tudor" , 2),
         ("2026-11-15" , "Steaua", "P15" , 0),
         
]

all_matches=rapid+steaua

total=0
for date,opponent,player,goals in all_matches:
    total=total+goals
print(total)

total1={}
for date,opponent,player,goals in all_matches:
    total1[player]=total1.get(player,0)+goals
print(total1)

quarters=[2 , 5,1 ,4]
total2=0
maxim=0
best_quarter=1
cnt=0
for goals in quarters:
    total2=total2+goals
    cnt=cnt+1
    if maxim<goals:
        maxim=goals 
        best_quarter=cnt
print(total2, maxim,best_quarter)

percent=0
def man_up_percent(scored,chances):
    if chances==0:
        return 0
    percent=(100*scored)/chances
    return percent
print(man_up_percent(0,0) )
print(man_up_percent(3,8))

text="python"
rezultat=""
for litera in text:
    rezultat=litera + rezultat
print(rezultat)

import pandas as pd
df= pd.DataFrame(all_matches, columns=["date", "opponent","player","goals"])

totals_pd=df.groupby("player")["goals"].sum()
totals_sorted=totals_pd.sort_values(ascending=False)
print(totals_pd)

totals_sorted.plot(kind="bar")
plt.title("Goals per player in the U20 Romanian water polo championship 2026-27")
plt.savefig("/storage/emulated/0/Download/goals_per_player.png")
plt.tight_layout()
plt.savefig("/storage/emulated/0/Download/goals_per_player.png")
plt.show()
