
import random
import matplotlib.pyplot as plt
import numpy as np

import locale

import tkinter as tk
from tkinter import ttk

locale.setlocale(locale.LC_ALL, 'en_US')

individuals = 5084000
hospitalisations = 0
hospitalCapacity = 12200
deaths = 0
testedCases = 0
inHospital = [False]
recoveries = 0
dayInfected = [0]
infectedTotal = 0
infected = [False]
immune = [False]
health = [100]
tested = [False]
lastContact = [0]
isolating = [False]
casesFound = False
#infectedBy = [0]
vaccinated = [False]
vaccineHesitancy = [50]
variant = [0]
age = [10]


days = []
newCases = []
newUnknownCases = []
newDeaths = []
newDeathsUnvaccinated = []
hospitalisationChart = []
unvaccinatedHospitalisationChart = []

vaccinatedCases = []
unvaccinatedCases = []

variant0Cases = []
variant1Cases = []

def showChart():
    x = days
    y = newCases
    y2 = newUnknownCases
    plt.figure().clear()
    plt.bar(x, y, 0.4, label='New cases (known source)')
    plt.bar(x, y2, 0.4, bottom=y, label='New cases (unknown source)')
    plt.xlabel('Day')
    plt.xlim(left=0, right=day+1)
    plt.ylabel('New cases')
    plt.title('New daily case detections')
    plt.legend()
    plt.show()

def showVariantChart():
    x = days
    y = variant0Cases
    y2 = variant1Cases
    plt.figure().clear()
    plt.bar(x, y, 0.4, label='New cases (Delta)', color='orange')
    plt.bar(x, y2, 0.4, bottom=y, label='New cases (Omicron)', color='green')
    plt.xlabel('Day')
    plt.xlim(left=0, right=day+1)
    plt.ylabel('New cases')
    plt.title('New daily case detections by variant')
    plt.legend()
    plt.show()

def showVaccinatedCasesChart():
    x = days
    y = vaccinatedCases
    y2 = unvaccinatedCases
    plt.figure().clear()
    plt.bar(x, y, 0.4, label='New cases (vaccinated)', color='black')
    plt.bar(x, y2, 0.4, bottom=y, label='New cases (unvaccinated)', color='red')
    plt.xlabel('Day')
    plt.xlim(left=0, right=day+1)
    plt.ylabel('New cases')
    plt.title('New daily case detections by vaccination status')
    plt.legend()
    plt.show()

def showDeathsChart():
    x = days
    y = newDeaths
    y2 = newDeathsUnvaccinated
    plt.figure().clear()
    plt.bar(x, y, 0.4, label='New deaths (vaccinated)', color='black')
    plt.bar(x, y2, 0.4, bottom=y, label='New deaths (unvaccinated)', color='red')
    plt.xlabel('Day')
    plt.xlim(left=0, right=day+1)
    plt.ylabel('New deaths')
    plt.title('New daily deaths by vaccination status')
    plt.legend()
    plt.show()

def showHospitalChart():
    x = days
    y = hospitalisationChart
    y2 = unvaccinatedHospitalisationChart
    plt.figure().clear()
    plt.bar(x, y, 0.4, label='Hospitalisations (vaccinated)', color='black')
    plt.bar(x, y2, 0.4, bottom=y, label='Hospitalisations (unvaccinated)', color='red')
    plt.xlabel('Day')
    plt.xlim(left=0, right=day+1)
    plt.ylabel('Cases in hospital')
    plt.title('Total cases in hospital by day by vaccination status')
    plt.legend()
    plt.show()

count = 0
while count < individuals:
    infected.append(False)
    tested.append(False)
    health.append(100)
    dayInfected.append(0)
    immune.append(False)
    inHospital.append(False)
    lastContact.append(0)
    isolating.append(False)
    #infectedBy.append(0)
    vaccinated.append(False)
    vaccineHesitancy.append(random.randint(0,100))
    variant.append(0)
    age.append(random.randint(0,80))
    count = count + 1

day = 0
daysInLockdown = 0
lockdown = False
mandatoryMasks = False
daysWithMasks = 0

baseSpreadThreshold = 45 #35
lockdownSpreadThreshold = 21 #35
maskSpreadThreshold = 11 #15

actionPoints = 15

contactTracingCapacity = 100

totalVaccineDoses = 0

startDate = random.randint(1,7)

vaccinatedHospitalisations = 0
unvaccinatedHospitalisations = 0

expandedRollout = False

def nextDay():
    global lockdown
    global daysInLockdown
    global baseSpreadThreshold
    global lockdownSpreadThreshold
    global day
    global days
    global testedCases
    global individuals
    global infected
    global inHospital
    global health
    global immune
    global recoveries
    global hospitalisations
    global deaths
    global casesFound
    global testThreshold
    global testedCases
    global infectedTotal
    global newCases
    global dayLabel
    global casesLabel
    global hospitalLabel
    global recoveryLabel
    global deathsLabel
    global vaccineLabel

    global mandatoryMasks
    global daysWithMasks
    global maskSpreadThreshold
    global contactTracingCapacity

    global totalVaccineDoses

    global startDate
    global vaccinatedCases
    global unvaccinatedCases

    global vaccinatedHospitalisations
    global unvaccinatedHospitalisations

    global newDeathsUnvaccinated

    global variant0Cases
    global variant1Cases

    global expandedRollout
    global eligiblePopulationLabel

    global progressBar
    global root

    if day == startDate:
        infected[0] = True
        dayInfected[0] = day
        infectedTotal = infectedTotal + 1

    contactsTraced = 0
    isolatingCases = 0

    testingCapacity = random.randint(45000,60000)
    testsConducted = 0

    vaccinesDosesCapacity = random.randint(25000,45000)
    vaccineDoses = 0

    deathsOutsideHospital = 0

    dailyVaccinatedCases = 0
    dailyUnvaccinatedCases = 0

    dailyVaccinatedDeaths = 0
    dailyUnvaccinatedDeaths = 0

    dailyVariant0Cases = 0
    dailyVariant1Cases = 0

    spreadThreshold = baseSpreadThreshold
    if lockdown:
        daysInLockdown = daysInLockdown + 1
        if daysInLockdown < 6:
            spreadThreshold = spreadThreshold + lockdownSpreadThreshold*daysInLockdown/6
        else:
            spreadThreshold = spreadThreshold + lockdownSpreadThreshold
    if mandatoryMasks:
        daysWithMasks = daysWithMasks + 1
        if daysWithMasks < 6:
            spreadThreshold = spreadThreshold + maskSpreadThreshold*daysWithMasks/6
        else:
            spreadThreshold = spreadThreshold + maskSpreadThreshold

    day = day + 1
    days.append(day)
    prevCases = testedCases
    prevDeaths = deaths
    count = 0
    while count < individuals:
        if infected[count] == True:
            if inHospital[count] == True:
                # if vaccinated[count] == True:
                #     health[count] = health[count] + np.random.normal(7,8)
                # else:
                #     health[count] = health[count] + np.random.normal(5,10)
                healthChange = 7.0
                if vaccinated[count] == True:
                    healthChange = healthChange + 1.8
                else:
                    healthChange = healthChange - 1.0
                if age[count] > 64:
                    healthChange = healthChange - 2.5
                elif age[count] < 16:
                    healthChange = healthChange + 1.0
                if variant[count] == 0:
                    healthChange = healthChange - 0.5
                else:
                    healthChange = healthChange + 2.0
                health[count] = health[count] + np.random.normal(healthChange,8.0)
                if health[count] > 90:
                    infected[count] = False
                    immune[count] = True
                    recoveries = recoveries + 1
                    hospitalisations = hospitalisations - 1
                    if vaccinated[count] == True:
                        vaccinatedHospitalisations = vaccinatedHospitalisations - 1
                    else:
                        unvaccinatedHospitalisations = unvaccinatedHospitalisations - 1
                elif health[count] < 20:
                    infected[count] = False
                    immune[count] = True
                    deaths = deaths + 1
                    hospitalisations = hospitalisations - 1
                    if vaccinated[count] == True:
                        vaccinatedHospitalisations = vaccinatedHospitalisations - 1
                        dailyVaccinatedDeaths = dailyVaccinatedDeaths + 1
                    else:
                        unvaccinatedHospitalisations = unvaccinatedHospitalisations - 1
                        dailyUnvaccinatedDeaths = dailyUnvaccinatedDeaths + 1
            else:
                healthChange = 0
                if day - dayInfected[count] < 8:
                    healthChange = healthChange - 2.0
                else:
                    healthChange = healthChange + 1.5
                if vaccinated[count] == True:
                    healthChange = healthChange + 1.8
                else:
                    healthChange = healthChange - 1.0
                if age[count] > 64:
                    healthChange = healthChange - 2.5
                elif age[count] < 16:
                    healthChange = healthChange + 1.0
                if variant[count] == 0:
                    healthChange = healthChange - 0.5
                else:
                    healthChange = healthChange + 2.0
                #else:
                    #healthChange = healthChange + 0.0
                health[count] = health[count] + np.random.normal(healthChange,4.5)
                # if day - dayInfected[count] < 7 and vaccinated[count] == True:
                #     health[count] = health[count] + np.random.normal(-1.8,3.4)
                # elif day- dayInfected[count] < 7:
                #     health[count] = health[count] + np.random.normal(-4.1,5) # -2.5 felt like a good Omicron mean # - abs(np.random.normal(1)*5) # - random.randint(0,10)
                # elif day - dayInfected[count] >= 7 and vaccinated[count] == True:
                #     health[count] = health[count] + np.random.normal(1,4)
                # else:
                #     health[count] = health[count] + np.random.normal(0.5,5)
                if tested[count] == False and day - dayInfected[count] > 0 and testsConducted < testingCapacity: #health[count] < 95 and
                    # if casesFound == False: removed as isolating should cover this now
                    #     testThreshold = health[count] + 10
                    # else:
                    #     testThreshold = health[count] - 20
                    testThreshold = health[count]
                    if isolating[count] == True:
                        testThreshold = testThreshold - 30
                    else:
                        testThreshold = testThreshold
                    toTest = np.random.normal(0,18)
                    toTest = 50 + abs(toTest)
                    #toTest = np.random.normal(70,17) #random.randint(0,100)
                    if toTest > testThreshold:
                        testsConducted = testsConducted + 1
                        tested[count] = True
                        testedCases = testedCases + 1
                        # casesFound = True
                        if isolating[count] == True:
                            isolatingCases = isolatingCases + 1

                        if vaccinated[count] == True:
                            dailyVaccinatedCases = dailyVaccinatedCases + 1
                        else:
                            dailyUnvaccinatedCases = dailyUnvaccinatedCases + 1

                        if variant[count] == 0:
                            dailyVariant0Cases = dailyVariant0Cases + 1
                        else:
                            dailyVariant1Cases = dailyVariant1Cases + 1
                        # if tested[infectedBy[count]] == True and random.randint(0,5) == 1:
                        #     isolatingCases = isolatingCases + 1
                        isolating[count] = True
                if tested[count] == True:
                    if contactsTraced < contactTracingCapacity and lastContact[count] > 0:
                        if infected[lastContact[count]] == True and tested[lastContact[count]] == False: # and random.randint(0,5) > 1: # and day - dayInfected[lastContact[count]] > 0:
                            isolating[lastContact[count]] = True
                        contactsTraced = contactsTraced + 1
                        lastContact[count] = 0
                if health[count] < 50:
                    if hospitalisations < hospitalCapacity:
                        hospitalisations = hospitalisations + 1
                        if vaccinated[count] == True:
                            vaccinatedHospitalisations = vaccinatedHospitalisations + 1
                        else:
                            unvaccinatedHospitalisations = unvaccinatedHospitalisations + 1
                        if tested[count] == False:
                            tested[count] = True
                            testedCases = testedCases + 1

                            if isolating[count] == True:
                                isolatingCases = isolatingCases + 1

                            if vaccinated[count] == True:
                                dailyVaccinatedCases = dailyVaccinatedCases + 1
                            else:
                                dailyUnvaccinatedCases = dailyUnvaccinatedCases + 1

                            if variant[count] == 0:
                                dailyVariant0Cases = dailyVariant0Cases + 1
                            else:
                                dailyVariant1Cases = dailyVariant1Cases + 1

                            isolating[count] = True
                        inHospital[count] = True
                    else:
                        if health[count] < 30: #if no hospitals available and health below 30, then death
                            infected[count] = False
                            immune[count] = True
                            deaths = deaths + 1
                            deathsOutsideHospital = deathsOutsideHospital + 1
                            if vaccinated[count] == True:
                                dailyVaccinatedDeaths = dailyVaccinatedDeaths + 1
                            else:
                                dailyUnvaccinatedDeaths = dailyUnvaccinatedDeaths + 1
                            if tested[count] == False:
                                tested[count] = True
                                testedCases = testedCases + 1 #TODO: add a notification for cases detected post-mortem
                                if isolating[count] == True:
                                    isolatingCases = isolatingCases + 1

                                if vaccinated[count] == True:
                                    dailyVaccinatedCases = dailyVaccinatedCases + 1
                                else:
                                    dailyUnvaccinatedCases = dailyUnvaccinatedCases + 1

                                if variant[count] == 0:
                                    dailyVariant0Cases = dailyVariant0Cases + 1
                                else:
                                    dailyVariant1Cases = dailyVariant1Cases + 1

                                isolating[count] = True
                elif day - dayInfected[count] > 7 and health[count] > 75:
                    infected[count] = False
                    immune[count] = True
                    if tested[count] == True: #remove this for debugging to see all recoveries
                        recoveries = recoveries + 1
                elif isolating[count] == False and day - dayInfected[count] > 0: # ADD TO CHANGELOG: MADE IT SO PEOPLE CAN'T INFECT PEOPLE SAME DAY THEY ARE INFECTED.
                    ifSpread = random.randint(0,100) #0
                    # if variant[count] == 0:
                    #     ifSpread = random.randint(0,100)
                    # else:
                    #     ifSpread = random.randint(10,110)
                    if ifSpread > spreadThreshold:
                        if vaccinated[count] == True and variant[count] == 0:
                            if random.randint(0,100) > 57:
                                spreadingTo = random.randint(0,individuals)
                                lastContact[count] = spreadingTo
                                if infected[spreadingTo] == False and immune[spreadingTo] == False:
                                    if vaccinated[spreadingTo] == True and variant[count] == 0:
                                        if random.randint(0,10) > 3:
                                            infected[spreadingTo] = True
                                            variant[spreadingTo] = variant[count]
                                            if variant[count] == 0:
                                                if random.randint(0,1000) == 985 and day > 60:
                                                    variant[spreadingTo] = 1
                                            dayInfected[spreadingTo] = day
                                            #infectedBy[spreadingTo] = count
                                            infectedTotal = infectedTotal + 1
                                    else:
                                        infected[spreadingTo] = True
                                        variant[spreadingTo] = variant[count]
                                        if variant[count] == 0:
                                            if random.randint(0,1000) == 985 and day > 60:
                                                variant[spreadingTo] = 1
                                        dayInfected[spreadingTo] = day
                                        #infectedBy[spreadingTo] = count
                                        infectedTotal = infectedTotal + 1
                        else:
                            spreadingTo = random.randint(0,individuals)
                            lastContact[count] = spreadingTo
                            if infected[spreadingTo] == False and immune[spreadingTo] == False:
                                infected[spreadingTo] = True
                                variant[spreadingTo] = variant[count]
                                if variant[count] == 0:
                                    if random.randint(0,1000) == 985 and day > 60:
                                        variant[spreadingTo] = 1
                                dayInfected[spreadingTo] = day
                                #infectedBy[spreadingTo] = count
                                infectedTotal = infectedTotal + 1
            #print(count, infected[count], health[count])
        elif vaccinated[count] == False:
            if vaccineDoses < vaccinesDosesCapacity:
                if age[count] > 64:
                    if np.random.normal(50,18.5) <= vaccineHesitancy[count]:
                        vaccinated[count] = True
                        vaccineDoses = vaccineDoses + 1
                elif expandedRollout == True and age[count] > 17:
                    if np.random.normal(50,17.25) <= vaccineHesitancy[count]:
                        vaccinated[count] = True
                        vaccineDoses = vaccineDoses + 1
        count = count + 1
        if count % 125000 == 0:
            progressBar['value'] = count / individuals * 100
            root.update_idletasks()
    newCases.append(isolatingCases)
    newUnknownCases.append(testedCases - prevCases - isolatingCases)
    hospitalisationChart.append(vaccinatedHospitalisations)
    unvaccinatedHospitalisationChart.append(unvaccinatedHospitalisations)
    newDeaths.append(dailyVaccinatedDeaths)
    newDeathsUnvaccinated.append(dailyUnvaccinatedDeaths)
    vaccinatedCases.append(dailyVaccinatedCases)
    unvaccinatedCases.append(dailyUnvaccinatedCases)

    variant0Cases.append(dailyVariant0Cases)
    variant1Cases.append(dailyVariant1Cases)
    dayLabel.config(text="Day " + str(day))

    progressBar['value'] = 100
    root.update_idletasks()

    print('Day ', day, ': ', dailyVariant0Cases, ', ', dailyVariant1Cases, infectedTotal, testedCases)

    #print(infectedTotal, ' infected cases', testedCases, 'detected cases,', hospitalisations, 'in hospital,', recoveries, 'recoveries,', deaths, 'deaths,', contactsTraced, 'contacts traced')
    casesLabel.config(text=locale.format_string("%d", testedCases, grouping=True) + " detected cases (+" + locale.format_string("%d", testedCases - prevCases, grouping=True) + ": " + locale.format_string("%d", testedCases - prevCases - isolatingCases, grouping=True) + " unknown)")
    hospitalLabel.config(text=locale.format_string("%d", hospitalisations, grouping=True) + " cases in hospital")
    recoveryLabel.config(text=locale.format_string("%d", recoveries, grouping=True) + " recoveries")
    totalVaccineDoses = totalVaccineDoses + vaccineDoses
    vaccineLabel.config(text=locale.format_string("%d", totalVaccineDoses, grouping=True) + " vaccine doses administered (+" + locale.format_string("%d", vaccineDoses, grouping=True) + ")")
    deathsLabel.config(text=locale.format_string("%d", deaths, grouping=True) + " deaths (+" + locale.format_string("%d", deaths - prevDeaths, grouping=True) + ": " + locale.format_string("%d", deathsOutsideHospital, grouping=True) + " outside hospital)")
    # while deciding:
    #     print("What do you want to do?")
    #     inputString = input()
    #     if inputString == "exit":
    #         deciding = False
    #         running = False
    #     if inputString == "next":
    #         deciding = False
    #     if inputString == "chart":
    #         showChart()
#     if inputString == "lockdown":
    #         if lockdown == False:
    #             print("locking down")
    #             lockdown = True
    #             daysInLockdown = 0
    #         else:
    #             print("ending lockdown")
    #             lockdown = False
    #             daysInLockdown = 0

def toggleLockdown():
    global lockdown
    global daysInLockdown
    global enterLockdownButton
    if lockdown == False:
        lockdown = True
        daysInLockdown = 0
        enterLockdownButton.config(text="End Lockdown")
    else:
        lockdown = False
        daysInLockdown = 0
        enterLockdownButton.config(text="Start Lockdown")

def toggleMasks():
    global mandatoryMasks
    global daysWithMasks
    global mandateMasksButton
    if mandatoryMasks == False:
        mandatoryMasks = True
        daysWithMasks = 0
        mandateMasksButton.config(text="End Mask Mandate")
    else:
        mandatoryMasks = False
        daysWithMasks = 0
        mandateMasksButton.config(text="Mandate Masks")

def expandRollout():
    global expandedRollout
    expandedRollout = True
    countEligiblePopulation()

def countEligiblePopulation():
    global expandedRollout
    global individuals
    global age
    global eligiblePopulationLabel
    eligiblePopulation = 0
    count = 0
    while count < individuals:
        if age[count] > 64:
            eligiblePopulation = eligiblePopulation + 1
        elif expandedRollout == True and age[count] > 17:
            eligiblePopulation = eligiblePopulation + 1
        count = count + 1
    eligiblePopulationLabel.config(text="Eligible population: " + locale.format_string("%d", eligiblePopulation, grouping=True))


root = tk.Tk()
root.title('NZ Individuals COVID Simulator')
root.geometry("400x500")

style = ttk.Style(root)
style.theme_use('xpnative')

dayLabel = ttk.Label(root, text="Day 0", font=("Arial", 14, "bold"))
dayLabel.pack(pady=10)

notebook = ttk.Notebook(root)
notebook.pack(pady=10)

frame1 = tk.Frame(notebook)
frame2 = tk.Frame(notebook)
frame3 = tk.Frame(notebook)

frame1.pack(fill=tk.BOTH, expand=1)
frame2.pack(fill="both", expand=1)
frame3.pack(fill="both", expand=1)

notebook.add(frame1, text="Graphs")
notebook.add(frame2, text="Restrictions")
notebook.add(frame3, text="Vaccination")

expandRolloutButton = ttk.Button(frame3, text="Expand rollout to 18+", command=expandRollout)
expandRolloutButton.pack(pady=5)

eligiblePopulationLabel = ttk.Label(frame3, text="Eligible population: ")
eligiblePopulationLabel.pack(pady=5)

countEligiblePopulation()

showGraphButton = ttk.Button(frame1, text="Show Cases Chart", command=showChart)
showGraphButton.pack(pady=5)

showVaccinatedGraphButton = ttk.Button(frame1, text="Show Vaccine Cases Chart", command=showVaccinatedCasesChart)
showVaccinatedGraphButton.pack(pady=5)

showVariantChartButton = ttk.Button(frame1, text="Show Variant Cases Chart", command=showVariantChart)
showVariantChartButton.pack(pady=5)

showHospitalGraphButton = ttk.Button(frame1, text="Show Hospital Chart", command=showHospitalChart)
showHospitalGraphButton.pack(pady=5)

showDeathsGraphButton = ttk.Button(frame1, text="Show Deaths Chart", command=showDeathsChart)
showDeathsGraphButton.pack(pady=5)

enterLockdownButton = ttk.Button(frame2, text="Start Lockdown", command=toggleLockdown)
enterLockdownButton.pack(pady=5)

mandateMasksButton = ttk.Button(frame2, text="Mandate Masks", command=toggleMasks)
mandateMasksButton.pack(pady=5)

populationLabel = ttk.Label(root, text="5,084,000 population")
populationLabel.pack(pady=5)

vaccineLabel = ttk.Label(root, text="0 vaccine doses administered")
vaccineLabel.pack(pady=5)

casesLabel = ttk.Label(root, text="0 detected cases")
casesLabel.pack(pady=5)

hospitalLabel = ttk.Label(root, text="0 cases in hospital")
hospitalLabel.pack(pady=5)

recoveryLabel = ttk.Label(root, text="0 recoveries")
recoveryLabel.pack(pady=5)

deathsLabel = ttk.Label(root, text="0 deaths")
deathsLabel.pack(pady=5)

nextDayButton = ttk.Button(root, text="Next Day", command=nextDay)
nextDayButton.pack(pady=5)

progressBar = ttk.Progressbar(root, orient='horizontal', length=100, mode="determinate")
progressBar.pack(expand=True, pady=5, fill=tk.X)

root.mainloop()
