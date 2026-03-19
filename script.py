import numpy as np
import matplotlib.pyplot as plt


# #Exo1

# data_max = np.genfromtxt('./data/2016/tmax.csv')
# data_min = np.genfromtxt('./data/2016/tmin.csv')
# data_moy = np.genfromtxt('./data/2016/tmoy.csv')
# # print(data_max, data_min, data_moy)

# #Exo2

# liste_data=np.column_stack((data_max, data_min, data_moy))
# # print(liste_data)

# #Exo3

# data_con=np.concatenate(liste_data)
# new_liste_data=np.column_stack((liste_data, data_con))
# print(new_liste_data)

#Exo4

# for i in range(7):
#     annee=2016+i
#     data_max_boucle=np.genfromtxt('./data/'+str(annee)+'/tmax.csv')
#     data_min_boucle=np.genfromtxt('./data/'+str(annee)+'/tmin.csv')
#     data_moy_boucle=np.genfromtxt('./data/'+str(annee)+'/tmoy.csv')
#     # print(data_max_boucle, data_min_boucle, data_moy_boucle)
#     liste_data_boucle=np.column_stack((data_max_boucle,data_min_boucle,data_moy_boucle))
#     print(liste_data_boucle)

#Exo5

data_max_array=[]
data_min_array=[]
data_moy_array=[]
data_moy_ecart_array=[]
for i in range(7):
     annee=2016+i
     temp=[]
     data_max_boucle=np.genfromtxt('./data/'+str(annee)+'/tmax.csv')
     data_min_boucle=np.genfromtxt('./data/'+str(annee)+'/tmin.csv')
     data_moy_boucle=np.genfromtxt('./data/'+str(annee)+'/tmoy.csv')
     temp_max=int(np.max(data_max_boucle))
     data_max_array.append(temp_max)
     temp_min=int(np.min(data_min_boucle))
     data_min_array.append(temp_min)
     temp.append(temp_max)
     temp.append(temp_min)
     temp_moy=int(np.mean(data_moy_boucle))
     data_moy_array.append(temp_moy)
     temp_moy_ecart=np.mean(temp)
     data_moy_ecart_array.append(temp_moy_ecart)
    #  print('En '+str(annee)+' la temperature max était : '+str(temp_max)+' , la minimale était : '+str(temp_min)+' , la moyenne etait de : '+str(temp_moy)+" et l'écart moyen des températures est de "+str(temp_moy_ecart))

#Exo6

plt.plot(data_max_array, color='red')
plt.title('temp max')
plt.ylabel('temperature')
plt.xlabel('année')
plt.legend("température maximale sur l'année")
plt.show()

plt.plot(data_min_array, color='blue')
plt.title('temp min')
plt.ylabel('temperature')
plt.xlabel('année')
plt.legend("température minimum sur l'année")
plt.show()

plt.plot(data_moy_array, color='yellow')
plt.title('temp moyenne')
plt.ylabel('temperature')
plt.xlabel('année')
plt.legend("température moyenne sur l'année")
plt.show()

plt.plot(data_moy_ecart_array, color='green')
plt.title('moyenne ecart temperature')
plt.ylabel('temperature')
plt.xlabel('année')
plt.legend('température moyenne des écarts')
plt.show()

#Exo7
#J'observe que la moyenne des température augmente en 2022 et que la température globale augmente au fil du temps augmente comme annoncé par les scientifiques depuis des décennies.