import joblib
import os
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


model_path = os.path.join(settings.BASE_DIR, 'hremploye_model.pkl')
model = joblib.load(model_path)

scaler_path = os.path.join(settings.BASE_DIR, 'hremploye_scaler.pkl')
scaler = joblib.load(scaler_path)

BusinessTravel_list = ['Travel_Frequently', 'Travel_Rarely']
Department_list = ['Research & Development', 'Sales']
EducationField_list = ['Life Sciences', 'Marketing', 'Medical', 'Other', 'Technical Degree']
Gender_list = ['Male']
JobRole_list = ['Human Resources', 'Laboratory Technician', 'Manager', 'Manufacturing Director',
    'Research Director', 'Research Scientist', 'Sales Executive', 'Sales Representative']
MaritalStatus_list = ['Married', 'Single']
OverTime_list = ['Yes']


class HREmployeePredictAPIView(APIView):
    def post(self, request):
        try:
            data_dict = request.data.copy()
            BusinessTravel = data_dict.pop('BusinessTravel')
            BusinessTravel_encoded = [1 if BusinessTravel == i else 0 for i in BusinessTravel_list]

            Department = data_dict.pop('Department')
            Department_encoded = [1 if Department == i else 0 for i in Department_list]

            EducationField = data_dict.pop('EducationField')
            EducationField_encoded = [1 if EducationField == i else 0 for i in EducationField_list]

            Gender = data_dict.pop('Gender')
            Gender_encoded = [1 if Gender == i else 0 for i in Gender_list]

            JobRole = data_dict.pop('JobRole')
            JobRole_encoded = [1 if JobRole == i else 0 for i in JobRole_list]

            MaritalStatus = data_dict.pop('MaritalStatus')
            MaritalStatus_encoded = [1 if MaritalStatus == i else 0 for i in MaritalStatus_list]


            OverTime = data_dict.pop('OverTime')
            OverTime_encoded = [1 if OverTime == i else 0 for i in OverTime_list]

            final_data = (list(data_dict.values()) + BusinessTravel_encoded + Department_encoded
                + EducationField_encoded + Gender_encoded + JobRole_encoded+ MaritalStatus_encoded
                + OverTime_encoded)

            scaled = scaler.transform([final_data])
            pred = model.predict(scaled)[0]
            answer = "Will Leave" if pred == 1 else "Will Stay"

            return Response({"prediction": answer})


        except Exception as e:return Response({"error": str(e)},
                                              status=status.HTTP_400_BAD_REQUEST)
