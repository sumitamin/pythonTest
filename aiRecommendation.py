# %matplotlib inline

import sys
import numpy as np
import pandas as pd
import json
import matplotlib.pyplot as plt
from collections import defaultdict
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from pandas.io.json import json_normalize
from pymongo import MongoClient
from bson.objectid import ObjectId

# mongodb connection
# client = MongoClient('mongodb://liveExpertron:ExpNode2019@13.235.91.236:27017/expertrons?authSource=admin')
client = MongoClient('mongodb://liveExpertron:ExpNode2019@13.235.91.236:27017/testexpertrons?authSource=admin')
db = client.get_database("testexpertrons")

userArray = json.loads(sys.argv[1])
pipeline = [
     {"$match": {"_id" : ObjectId(userArray['userId'])} },
     {
        '$lookup': {
            'from': 'educations',
            'let': {"uid":  '$_id'},
            'pipeline': [
                {'$match' : { '$expr' : {'$eq':  ['$userid', '$$uid' ] } } },
                {
                    '$lookup': {
                        'from': 'colleges',
                        'let': {"cid":  '$college_name'},
                        'pipeline': [
                            {'$match' : { '$expr' : {'$eq':  ['$_id', '$$cid' ] } } },
                            ],
                        'as': 'college_name'
                    }
                },
                {
                    '$lookup': {
                        'from': 'departments',
                        'let': {"did":  '$department'},
                        'pipeline': [
                            {'$match' : { '$expr' : {'$eq':  ['$_id', '$$did' ] } } },
                            ],
                        'as': 'department'
                    }
                },
                {
                    '$lookup': {
                        'from': 'programs',
                        'let': {"pid":  '$program'},
                        'pipeline': [
                            {'$match' : { '$expr' : {'$eq':  ['$_id', '$$pid' ] } } },
                            ],
                        'as': 'program'
                    }
                },
                ],
            'as': 'educations'
        }
    },
    {
        '$lookup': {
            'from': 'professionals',
            'let': {"uid":  '$_id'},
            'pipeline': [
                {'$match' : { '$expr' : {'$eq':  ['$userid', '$$uid' ] } } },

                {
                    '$lookup': {
                        'from': 'companies',
                        'let': {"cid":  '$company'},
                        'pipeline': [
                            {'$match' : { '$expr' : {'$eq':  ['$_id', '$$cid' ] } } },
                            ],
                        'as': 'company'
                    }
                },
                {
                    '$lookup': {
                        'from': 'designations',
                        'let': {"did":  '$designation'},
                        'pipeline': [
                            {'$match' : { '$expr' : {'$eq':  ['$_id', '$$did' ] } } },
                            ],
                        'as': 'designation'
                    }
                },
                {
                    '$lookup': {
                        'from': 'sectors',
                        'let': {"pid":  '$sector'},
                        'pipeline': [
                            {'$match' : { '$expr' : {'$eq':  ['$_id', '$$pid' ] } } },
                            ],
                        'as': 'sector'
                    }
                },
                ],
            'as': 'professionals'
        }
    },
    {
        '$lookup': {
            'from': 'educations',
            'let': {"uid":  '$_id'},
            'pipeline': [
                {'$match' : { '$expr' : {'$eq':  ['$userid', '$$uid' ] } } },
                {
                    '$lookup': {
                        'from': 'colleges',
                        'let': {"cid":  '$college_name'},
                        'pipeline': [
                            {'$match' : { '$expr' : {'$eq':  ['$_id', '$$cid' ] } } },
                            ],
                        'as': 'college_name'
                    }
                },
                {
                    '$lookup': {
                        'from': 'departments',
                        'let': {"did":  '$department'},
                        'pipeline': [
                            {'$match' : { '$expr' : {'$eq':  ['$_id', '$$did' ] } } },
                            ],
                        'as': 'department'
                    }
                },
                {
                    '$lookup': {
                        'from': 'programs',
                        'let': {"pid":  '$program'},
                        'pipeline': [
                            {'$match' : { '$expr' : {'$eq':  ['$_id', '$$pid' ] } } },
                            ],
                        'as': 'program'
                    }
                },
                ],
            'as': 'educations'
        }
    },
    {
        '$lookup': {
            'from': 'preferences',
            'let': {'uid':  '$_id'},
            'pipeline': [
                {'$match' : { '$expr' : {'$eq':  ['$userId', '$$uid' ] } } },
                {
                    '$lookup': {
                        'from': 'companies',
                        'let': {'cid':  '$company'},
                        'pipeline': [
                            { '$match' :{ '$expr' : { '$in' : ["$_id", "$$cid"] } } },
                            ],
                        'as': 'company'
                    }
                },
                {
                    '$lookup': {
                        'from': 'designations',
                        'let': {"did":  '$designation'},
                        'pipeline': [
                            { '$match' :{ '$expr' : { '$in' : ["$_id", "$$did"] } } },
                            ],
                        'as': 'designation'
                    }
                },
                {
                    '$lookup': {
                        'from': 'sectors',
                        'let': {"sid":  '$sector'},
                        'pipeline': [
                            { '$match' :{ '$expr' : { '$in' : ["$_id", "$$sid"] } } },
                            ],
                        'as': 'sector'
                    }
                },
                ],
            'as': 'preferences'
        }
    }
 ]
# get user data
userDetails = db.users.aggregate(pipeline)

userData = []

# get user data in appropriate format
for ind, doc in enumerate(userDetails):

    data = {
        'name': doc['fullName'] if 'fullName' in doc else '',
        'identity':ind,
        'userid':doc['_id'],
        'sector' : '',
        'company' : '',
        'designation' : '',
        'program' : '',
        'college' : '',
        'department' : '',
        }
    
    for eachProfessionals in doc['professionals']:
        for eachSectors in eachProfessionals['sector']:
            data['sector'] = data['sector']+" "+eachSectors['name'] if 'name' in eachSectors else data['sector']
        
        for eachCompanys in eachProfessionals['company']:
            data['company'] = data['company']+" "+eachCompanys['name'] if 'name' in eachCompanys else data['company']

        for eachDesignations in eachProfessionals['designation']:
            data['designation'] = data['designation']+" "+eachDesignations['name'] if 'name' in eachDesignations else data['designation']
    

    for eachEducations in doc['educations']:
        for eachPrograms in eachEducations['program']:
            data['program'] = data['program']+" "+eachPrograms['name'] if 'name' in eachPrograms else data['program']
        
        for eachColleges in eachEducations['college_name']:
            data['college'] = data['college']+" "+eachColleges['name'] if 'name' in eachColleges else data['college']

        for eachDepartments in eachEducations['department']:
            data['department'] = data['department']+" "+eachDepartments['name'] if 'name' in eachDepartments else data['department']

    for eachPreference in doc['preferences']:
        for eachSectors in eachPreference['sector']:
            data['sector'] = data['sector']+" "+eachSectors['name'] if 'name' in eachSectors else data['sector']
        
        for eachCompanys in eachPreference['company']:
            data['company'] = data['company']+" "+eachCompanys['name'] if 'name' in eachCompanys else data['company']

        for eachDesignations in eachPreference['designation']:
            data['designation'] = data['designation']+" "+eachDesignations['name'] if 'name' in eachDesignations else data['designation']

    userData.append(data)

# get user data in DataFrame
df2=pd.DataFrame.from_dict(json_normalize(userData), orient='columns')

# get mentor data
# mentorDetail = db.mentorbasicdetails.find({'email': 'likharsaurav@gmail.com'})
mentorDetail = db.mentorbasicdetails.find({'isMentorActive': True})
mentor = []

# get mentor data in appropriate format
for ind,doc in enumerate(mentorDetail):

    data = {
        'name':doc['fullName'],
        'identity':ind,
        'userid':doc['userId'],
        'sector' : '',
        'company' : '',
        'designation' : '',
        'program' : '',
        'college' : '',
        'department' : '',
        }

    for eachProfessionals in doc['professionals']:
        data['sector'] = data['sector']+" "+eachProfessionals['sectorName'] if 'sectorName' in eachProfessionals else data['sector']
        data['company'] = data['company']+" "+eachProfessionals['companyName'] if 'companyName' in eachProfessionals else data['company']
        data['designation'] = data['designation']+" "+eachProfessionals['designationName'] if 'designationName' in eachProfessionals else data['designation']
    
    for eachEducations in doc['educations']:
        data['program'] = data['program']+" "+eachEducations['programName'] if 'programName' in eachEducations else data['program']
        data['college'] = data['college']+" "+eachEducations['collegeName'] if 'collegeName' in eachEducations else data['college']
        data['department'] = data['department']+" "+eachEducations['departmentName'] if 'departmentName' in eachEducations  else data['department']
    
    mentor.append(data)
# print(mentor)

# get mentor data in DataFrame
df1=pd.DataFrame.from_dict(json_normalize(mentor), orient='columns')

df = df2.append(df1,ignore_index = True)
##df.head(3)


#create a list of important columns to keep
features = ['sector','company','program','department','college','designation']

#clean and process the data
for feature in features:
 df[feature] = df[feature].fillna('')  #fill any missing value with the empty string


 #create a function to combine the values of the important columns
def combine_features(row):
    return row['sector']+" "+row['company']+" "+row['program']+" "+row['department']+" "+row['college']+" "+row['designation']

#apply the function to each row in the data set to store the combined strings into a new column called combined_features
df['combined_features'] = df.apply(combine_features, axis = 1)

#convert a collection of text to a matrix of token counts
count_matrix = CountVectorizer().fit_transform(df['combined_features'])

#get the cosine similarity matrix from the count matrix
cosine_sim = cosine_similarity(count_matrix)

#get the number of rows and columns in cosine_sim
##cosine_sim.shape

#helper function to get the name from the id
def name_identity(identity):
    return df[df.identity == identity]['name'].values[0]

#helper function to get the id from the name
def identity_name(name):
    return df[df.name == name]['identity'].values[0] 

#the name of the user
user = df.loc[0,"name"]

#Find that name id
name_id = identity_name(user)

#enumerate through all the similarity scores of the 'user' to make a tuple of id and similarity index
similar_mentors = list( enumerate(cosine_sim[name_id]) )
# print(similar_mentors)

#sort the list of similar mentors in the order of similarity scores in descending order
sorted_similar_mentors = sorted(similar_mentors, key = lambda x:x[1], reverse = True)[2:]

# print(sorted_similar_mentors)
# exit()

identities =[x[0] for x in sorted_similar_mentors[0:5]]

x=identities
recommendedMentor = ''
for i in x :
    if (str(df.loc[i,"userid"]) != str(userArray['userId'])) :
        if (recommendedMentor) :
            recommendedMentor = recommendedMentor + ","
        recommendedMentor = recommendedMentor + str(df.loc[i,"userid"])

print(recommendedMentor)
