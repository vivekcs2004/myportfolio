from django.shortcuts import render

from django.views.generic import View
from django.http import JsonResponse

class AboutMeView(View):

    def get(self,request,*args,**kwargs):

        data = {
                "name": "Vivek CS",
                "role": "python django developer",
                "experience": "4 months",
                "email": "vivekcs@gmail.com",
                "location": "Kerala, India",
                "summary": "Passionate developer focused on real-world Django and full-stack development."
                }
        return JsonResponse(data)
    
class SkillsView(View):

    def get(self,request,*args,**kwargs):

        data = {
                "skills": [
                    {"name": "Python", "level": "Beginner"},
                    {"name": "Django", "level": "Beginner"},
                    {"name": "MySQL", "level": "Beginner"},
                   
                ]
                }

        return JsonResponse(data)
    
class ContactView(View):

    def get(self,request,*args,**kwargs):

        data = { "Phone":"1234567890",
                 "email":"vivek@gmail.com"

        }

        return JsonResponse(data)
    

class EducationView(View):

    def get(self,request,*args,**kwargs):

        data = {
                "education": {
                    
                    "degree": "Bachelor of CS",
                    "specialization": "Computer Science",
                    "institution": "prajyoti niketan",
                    "year": "2022-25"
                    
                }
                }
        return JsonResponse(data)
    
class HobbiesView(View):

    def get(self,request,*args,**kwargs):
        
        data ={
                "hobbies": [
                    "Teaching & Mentoring",
                    "Building Side Projects",
                    "Playing Cricket",
                    "Reading Tech Blogs",
                    "Content Creation"
                ]
                }
        
        return JsonResponse(data)

class ProjectsView(View):

    def get(self,request,*args,**kwargs):

        data={
            "project name" : "Snapnotify"
            ,"description":" face detection surveillance"
            ,"tech stack":"Python Flask Html"
        }

        return JsonResponse(data)