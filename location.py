import sys
import requests
import json
import webbrowser
import os
import re
#from mpl_toolkits.basemap import Basemap
#import matplotlib.pyplot as plt
#import numpy as np 
#import codecs

#api keys are hidden

def fetch(addr): #fetches data using api key in environment variable
    ip = str(addr)
    try:
        response = requests.get("http://api.ipstack.com/" + ip + "?access_key=ef78e2133916344cc3b6811ddfa32e05")
    except:
        print("connection error")
    return response.json(), response.status_code


def main():
    try:
        ip=requests.get('https://api.ipify.org').text
    except:
        ip = '0.0.0.0'
        return
    data,status=fetch(ip)
    return data['city'],data['region_name']
	
if __name__ == "__main__":
    city,state ,data= main()
    print(data)