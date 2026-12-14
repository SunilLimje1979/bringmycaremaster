from django.shortcuts import render
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
# from .models import *
# from .serializers import  *
from rest_framework import serializers
from django.db.models import Q
from django.utils import timezone
from rest_framework.decorators import api_view
from medicify_project.models import * 
from medicify_project.serializers import *
from django.contrib.auth import authenticate
from datetime import datetime,timedelta,time
import firebase_admin
from firebase_admin import credentials, messaging
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
# Create your views here.

@api_view(['POST'])
def get_datacodemaster(request):
    debug = ""
    res = {'message_code': 999, 'message_text': 'Functional part is commented.', 'message_data': [], 'message_debug': debug}
        

    DataCodeId = request.data.get('DataCodeId', '')

    if not DataCodeId:
        res = {'message_code': 999, 'message_text': 'Data code id is required.'}
    else:
        try:
            
            # Fetch data using Django ORM
            datacodemaster = Tbldatacodemaster.objects.filter(
                Q(datacodeid=DataCodeId)
            )

            # Serialize the data
            serializer = DataCodeMasterSerializer(datacodemaster, many=True)
            result = serializer.data

            if result:
                res = {
                    'message_code': 1000,
                    'message_text': "Data code masters retrieved successfully.",
                    'message_data': result,
                    'message_debug': [{"Debug": debug}] if debug != "" else []
                }
            else:
                res = {
                    'message_code': 999,
                    'message_text': "Data code masters for this data code id not found.",
                    'message_data': [],
                    'message_debug': [{"Debug": debug}] if debug != "" else []
                }

        except Exception as e:
            res = {'message_code': 999, 'message_text': f"Error: {str(e)}"}

    return Response(res, status=status.HTTP_200_OK)


# @api_view(['POST'])
# def insert_datacodemaster(request):
    
#     debug = ""
#     res = {'message_code': 999, 'message_text': 'Functional part is commented.', 'message_data': [], 'message_debug': debug}
     
#     # Extract data from request
#     DataCodeName = request.data.get('DataCodeName', '')
#     DataCodeValue = request.data.get('DataCodeValue', '')
#     DataCodeDescription = request.data.get('DataCodeDescription', '')

#     # Validate appointment_id
#     if not DataCodeName:
#         res = {'message_code': 999,'message_text': 'Data code name is required'}
#     elif not DataCodeValue:
#         res = {'message_code': 999,'message_text': 'Data code value is required'}
#     elif not DataCodeDescription:
#         res = {'message_code': 999,'message_text': 'Data code description is required'}
#     else:
#         try:
            
#             datacodemaster = Tbldatacodemaster.objects.create(
#                 datacodename=DataCodeName,
#                 datacodevalue=DataCodeValue,
#                 datacodedescription=DataCodeDescription
#             )

#             res = {
#                 'message_code': 1000,
#                 'message_text': 'Data code master insert successfully',
#                 'message_data':{'DataCodeId': str(datacodemaster.datacodeid)},
#                 'message_debug': [{"Debug": debug}] if debug != "" else []
#             }

#         except Tbldatacodemaster.DoesNotExist:
#             res = {'message_code': 999, 'message_text': 'DataCodeMaster not found'}

#         except Exception as e:
#             res = {'message_code': 999, 'message_text': f'Error: {str(e)}'}

#     return Response(res, status=status.HTTP_200_OK)

@api_view(['POST'])
def update_datacodemaster(request):
    debug = ""
    res = {'message_code': 999, 'message_text': 'Functional part is commented.', 'message_data': [], 'message_debug': debug}
     
    # Extract data from request
    DataCodeId = request.data.get('DataCodeId', '')
    DataCodeName = request.data.get('DataCodeName', '')
    DataCodeValue = request.data.get('DataCodeValue', '')
    DataCodeDescription = request.data.get('DataCodeDescription', '')

    # Validate DataCodeId
    if not DataCodeId:
        res = {'message_code': 999, 'message_text': 'Data code id is required'}
    elif not DataCodeName:
        res = {'message_code': 999,'message_text': 'Data code name is required'}
    elif not DataCodeValue:
        res = {'message_code': 999,'message_text': 'Data code value is required'}
    elif not DataCodeDescription:
        res = {'message_code': 999,'message_text': 'Data code description is required'}
    else:
        try:
            # Retrieve the DataCodeMaster instance using ORM
            datacodemaster = Tbldatacodemaster.objects.get(datacodeid=DataCodeId)

            # Update the DataCodeMaster fields
            datacodemaster.datacodename = DataCodeName
            datacodemaster.datacodevalue = DataCodeValue
            datacodemaster.datacodedescription = DataCodeDescription
            datacodemaster.save()

            res = {
                'message_code': 1000,
                'message_text': 'Data code master updated successfully',
                'message_data': {'DataCodeId': str(datacodemaster.datacodeid)},
                'message_debug': [{"Debug": debug}] if debug != "" else []
            }

        except Tbldatacodemaster.DoesNotExist:
            res = {'message_code': 999, 'message_text': 'DataCodeMaster not found'}

        except Exception as e:
            res = {'message_code': 999, 'message_text': f'Error: {str(e)}'}

    return Response(res, status=status.HTTP_200_OK)


@api_view(['POST'])
def delete_datacodemaster(request):
    debug = ""
    res = {'message_code': 999, 'message_text': 'Functional part is commented.', 'message_data': [], 'message_debug': debug}
    
    DataCodeId = request.data.get('DataCodeId', '')

    if not DataCodeId:
        res = {'message_code': 999, 'message_text': 'Data code id is required.'}
    else:
        try:
            # Fetch data using Django ORM
            datacodemaster = Tbldatacodemaster.objects.filter(datacodeid=DataCodeId)

            # Check if the data exists
            if datacodemaster.exists():
                # Delete the data
                datacodemaster.delete()

                res = {
                    'message_code': 1000,
                    'message_text': "Data code master deleted successfully.",
                    'message_data': [{'DataCodeId': DataCodeId}],
                    'message_debug': [{"Debug": debug}] if debug != "" else []
                }
            else:
                res = {
                    'message_code': 999,
                    'message_text': "Data code master not found.",
                    'message_data': [],
                    'message_debug': [{"Debug": debug}] if debug != "" else []
                }

        except Exception as e:
            res = {'message_code': 999, 'message_text': f"Error: {str(e)}"}

    return Response(res, status=status.HTTP_200_OK)


@api_view(['POST'])
def get_medicine_instruction(request):
    debug = ""
    res = {'message_code': 999, 'message_text': 'Functional part is commented.', 'message_data': [], 'message_debug': debug}
        

    doctor_instruction_id = request.data.get('Doctor_Instruction_Id', '')

    if not doctor_instruction_id:
        res = {'message_code': 999, 'message_text': 'Doctor instruction id is required.'}
    else:
        try:
            
            # Fetch data using Django ORM
            medicine_instruction = TblmedicineInstructions.objects.filter(
                Q(doctor_instruction_id=doctor_instruction_id)
            )

            # Serialize the data
            serializer = TblmedicineInstructionsSerializer(medicine_instruction, many=True)
            result = serializer.data

            if result:
                res = {
                    'message_code': 1000,
                    'message_text': "Medicine instruction retrieved successfully.",
                    'message_data': result,
                    'message_debug': [{"Debug": debug}] if debug != "" else []
                }
            else:
                res = {
                    'message_code': 999,
                    'message_text': "Medicine instruction for this doctor instruction id not found.",
                    'message_data': [],
                    'message_debug': [{"Debug": debug}] if debug != "" else []
                }

        except Exception as e:
            res = {'message_code': 999, 'message_text': f"Error: {str(e)}"}

    return Response(res, status=status.HTTP_200_OK)


@api_view(['POST'])
def delete_medicine_instruction(request):
    debug = ""
    res = {'message_code': 999, 'message_text': 'Functional part is commented.', 'message_data': [], 'message_debug': debug}
    
    doctor_instruction_id = request.data.get('Doctor_Instruction_Id', '')

    if not doctor_instruction_id:
        res = {'message_code': 999, 'message_text': 'Doctor instruction id is required.'}
    else:
        try:
            # Fetch data using Django ORM
            medicine_instruction = TblmedicineInstructions.objects.filter(doctor_instruction_id=doctor_instruction_id)

            # Check if the data exists
            if medicine_instruction.exists():
                # Delete the data
                medicine_instruction.delete()

                res = {
                    'message_code': 1000,
                    'message_text': "Medicine instructions deleted successfully",
                    'message_data': [{'Doctor_Instruction_Id': doctor_instruction_id}],
                    'message_debug': [{"Debug": debug}] if debug != "" else []
                }
            else:
                res = {
                    'message_code': 999,
                    'message_text': "Medicine instructions not found.",
                    'message_data': [],
                    'message_debug': [{"Debug": debug}] if debug != "" else []
                }

        except Exception as e:
            res = {'message_code': 999, 'message_text': f"Error: {str(e)}"}

    return Response(res, status=status.HTTP_200_OK)

@api_view(['POST'])
def insert_medicine_instruction(request):
    debug = ""
    res = {'message_code': 999, 'message_text': 'Functional part is commented.', 'message_data': [], 'message_debug': debug}
    
    # Extract data from request
    doctor_id = request.data.get('Doctor_Id', '')
    instruction_language = request.data.get('Instruction_Language', '')
    instruction_text = request.data.get('Instruction_Text', '')

    # Validate inputs
    if not doctor_id:
        res = {'message_code': 999, 'message_text': 'Doctor id is required.'}
    elif not instruction_language:
        res = {'message_code': 999, 'message_text': 'Instruction language is required.'}
    elif not instruction_text:
        res = {'message_code': 999, 'message_text': 'Instruction text is required.'}
    else:
        try:
                
                medicine_data = {'doctor_id':doctor_id,
                        'instruction_language':instruction_language,
                         'instruction_text':instruction_text
                }
                medicine_instructionSerializer = TblmedicineInstructionsSerializer(data=medicine_data)
                if medicine_instructionSerializer.is_valid():
                    instance = medicine_instructionSerializer.save()
                    last_doctor_medicine_id = instance.doctor_instruction_id

                    res = {
                        'message_code': 1000,
                        'message_text': 'Success',
                        'message_data': {'last_doctor_medicine_id': str(last_doctor_medicine_id)},
                        'message_debug': debug if debug else []
                    }
                else:
                    res = {
                        'message_code': 2000,
                        'message_text': 'Validation Error',
                        'message_errors': medicine_instructionSerializer.errors
                    }

        except Exception as e:
            res = {'message_code': 999, 'message_text': f'Unable to insert Medicine instructions. Error: {str(e)}',
                   'message_data': [],
                   'message_debug': [] if debug == "" else [{'Debug': debug}]}

    return Response(res, status=status.HTTP_200_OK)

@api_view(['POST'])
def update_medicine_instruction(request):
    debug = ""
    res = {'message_code': 999, 'message_text': 'Functional part is commented.', 'message_data': [], 'message_debug': debug}

    # Extract data from request
    doctor_instruction_id = request.data.get('Doctor_Instruction_Id', '')
    doctor_id = request.data.get('Doctor_Id', '')
    instruction_language = request.data.get('Instruction_Language', '')
    instruction_text = request.data.get('Instruction_Text', '')

    # Validate inputs
    if not doctor_instruction_id:
        res = {'message_code': 999, 'message_text': 'Doctor instruction id is required.'}
    elif not doctor_id:
        res = {'message_code': 999, 'message_text': 'Doctor id is required.'}
    elif not instruction_language:
        res = {'message_code': 999, 'message_text': 'Instruction language is required.'}
    elif not instruction_text:
        res = {'message_code': 999, 'message_text': 'Instruction text is required.'}
    else:
        try:
            # Get MedicineInstructions instance
            medicine_data = {'doctor_id':doctor_id,
                        'instruction_language':instruction_language,
                         'instruction_text':instruction_text
                }
            medicine_instruction = TblmedicineInstructions.objects.get(doctor_instruction_id=doctor_instruction_id)


            serializer = TblmedicineInstructionsSerializer(medicine_instruction, data=medicine_data, partial=True)
            if serializer.is_valid():
                updated_data = serializer.validated_data  # Get the validated data after a successful update
                serializer.save()

                res = {
                        'message_code': 1000,
                        'message_text': 'Success',
                        'message_data': {'Doctor_Instruction_Id': str(doctor_instruction_id)},
                        'message_debug': debug if debug else []
                    }
            else:
                    res = {
                        'message_code': 2000,
                        'message_text': 'Validation Error',
                        'message_errors': serializer.errors
                    }

            
        except TblmedicineInstructions.DoesNotExist:
            res = {'message_code': 999, 'message_text': 'MedicineInstructions not found'}

        except Exception as e:
            res = {'message_code': 999, 'message_text': f'Error: {str(e)}',
                   'message_data': [],
                   'message_debug': [] if debug == "" else [{'Debug': debug}]}

    return Response(res, status=status.HTTP_200_OK)


@api_view(['POST'])
def get_datacodemaster_byname(request):
    debug = ""
    res = {'message_code': 999, 'message_text': 'Functional part is commented.', 'message_data': [], 'message_debug': debug}
        

    DataCodeName = request.data.get('DataCodeName', '')

    if not DataCodeName:
        res = {'message_code': 999, 'message_text': 'Data code name is required.'}
    else:
        try:
            
            # Fetch data using Django ORM
            datacodemaster = Tbldatacodemaster.objects.filter(
                Q(datacodename__iexact=DataCodeName)
            )

            # Serialize the data
            serializer = DataCodeMasterSerializer(datacodemaster, many=True)
            result = serializer.data

            if result:
                res = {
                    'message_code': 1000,
                    'message_text': "Data code masters retrieved successfully.",
                    'message_data': result,
                    'message_debug': [{"Debug": debug}] if debug != "" else []
                }
            else:
                res = {
                    'message_code': 999,
                    'message_text': "Data code masters for this data code name not found.",
                    'message_data': [],
                    'message_debug': [{"Debug": debug}] if debug != "" else []
                }

        except Exception as e:
            res = {'message_code': 999, 'message_text': f"Error: {str(e)}"}

    return Response(res, status=status.HTTP_200_OK)


# @api_view(['POST'])
# def get_medicine_instructionsbydoctorId(request):
#     debug = ""
#     res = {'message_code': 999, 'message_text': 'Functional part is commented.', 'message_data': [], 'message_debug': debug}
        

#     doctor_id = request.data.get('Doctor_Id', '')

#     if not doctor_id:
#         res = {'message_code': 999, 'message_text': 'Doctor id is required.'}
#     else:
#         try:
            
#             # Fetch data using Django ORM
#             medicine_instructionbydoctor_id = TblmedicineInstructions.objects.filter(
#                 Q(doctor_id=doctor_id)
#             )

#             # Serialize the data
#             serializer = TblmedicineInstructionsSerializer(medicine_instructionbydoctor_id, many=True)
#             result = serializer.data

#             if result:
#                 res = {
#                     'message_code': 1000,
#                     'message_text': "Medicine instruction by doctor id retrieved successfully.",
#                     'message_data': result,
#                     'message_debug': [{"Debug": debug}] if debug != "" else []
#                 }
#             else:
#                 res = {
#                     'message_code': 999,
#                     'message_text': "Medicine instruction for this doctor instruction id not found.",
#                     'message_data': [],
#                     'message_debug': [{"Debug": debug}] if debug != "" else []
#                 }

#         except Exception as e:
#             res = {'message_code': 999, 'message_text': f"Error: {str(e)}"}

#     return Response(res, status=status.HTTP_200_OK)
@api_view(['POST'])
def get_medicine_instructionsbydoctorId(request):
    debug = ""
    res = {'message_code': 999, 'message_text': 'Functional part is commented.', 'message_data': [], 'message_debug': debug}
        
    doctor_id = request.data.get('Doctor_Id', '')

    if not doctor_id:
        res = {'message_code': 999, 'message_text': 'Doctor id is required.'}
    else:
        try:
            # Fetch data including records where doctor_id is NULL
            medicine_instructionbydoctor_id = TblmedicineInstructions.objects.filter(
                Q(doctor_id=doctor_id) | Q(doctor_id__isnull=True)
            )

            # Serialize the data
            serializer = TblmedicineInstructionsSerializer(medicine_instructionbydoctor_id, many=True)
            result = serializer.data

            if result:
                res = {
                    'message_code': 1000,
                    'message_text': "Medicine instruction by doctor id retrieved successfully.",
                    'message_data': result,
                    'message_debug': [{"Debug": debug}] if debug != "" else []
                }
            else:
                res = {
                    'message_code': 999,
                    'message_text': "Medicine instruction for this doctor instruction id not found.",
                    'message_data': [],
                    'message_debug': [{"Debug": debug}] if debug != "" else []
                }

        except Exception as e:
            res = {'message_code': 999, 'message_text': f"Error: {str(e)}"}

    return Response(res, status=status.HTTP_200_OK)


###########################new updated api of datacodemaster
@api_view(["POST"])
def insert_datacodemaster(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Functional part is commented.',
        'message_data': [],
        'message_debug': debug
    }

    serializer = DataCodeMasterSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        response_data['message_code'] = 1000
        response_data['message_text'] = 'Data code master inserted successfully'
        response_data['message_data'] = {'datacodemaster_details': serializer.data}
    else:
        response_data['message_text'] = 'Invalid data provided.'
        response_data['message_data'] = serializer.errors

    return Response(response_data, status=status.HTTP_200_OK)


@api_view(["POST"])
def get_datacodemaster_by_name_and_doctor(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Functional part is commented.',
        'message_data': [],
        'message_debug': debug
    }

    datacodename = request.data.get('datacodename', None)
    doctor_id = request.data.get('doctor_id', None)

    if not datacodename:
        response_data['message_text'] = 'Data code name is required.'
        return Response(response_data, status=status.HTTP_200_OK)
    
    if doctor_id is not None:
        datacodes = Tbldatacodemaster.objects.filter(Q(datacodename=datacodename) & (Q(doctor_id=doctor_id) | Q(doctor_id__isnull=True)))
    else:
        datacodes = Tbldatacodemaster.objects.filter(datacodename=datacodename, doctor_id__isnull=True)

    if not datacodes.exists():
        response_data['message_text'] = 'No data code masters found.'
        return Response(response_data, status=status.HTTP_200_OK)

    # Serialize the data
    serializer = DataCodeMasterSerializer(datacodes, many=True)

    response_data['message_code'] = 1000
    response_data['message_text'] = 'Data code masters retrieved successfully.'
    response_data['message_data'] = serializer.data

    return Response(response_data, status=status.HTTP_200_OK)


# @api_view(["POST"])
# def update_datacodemaster_byid(request):
#     debug = []
#     response_data = {
#         'message_code': 999,
#         'message_text': 'Functional part is commented.',
#         'message_data': [],
#         'message_debug': debug
#     }

#     datacodeid = request.data.get('datacodeid', None)
#     if not datacodeid:
#         response_data['message_text'] = 'Data code ID is required.'
#         return Response(response_data, status=status.HTTP_200_OK)

#     try:
#         datacodemaster = Tbldatacodemaster.objects.get(pk=datacodeid)
#     except Tbldatacodemaster.DoesNotExist:
#         response_data['message_text'] = 'Data code master not found.'
#         return Response(response_data, status=status.HTTP_200_OK)

#     serializer = DataCodeMasterSerializer(datacodemaster, data=request.data, partial=True)
#     if serializer.is_valid():
#         serializer.save()
#         response_data['message_code'] = 1000
#         response_data['message_text'] = 'Data code master updated successfully.'
#         response_data['message_data'] = serializer.data
#         return Response(response_data, status=status.HTTP_200_OK)
#     else:
#         response_data['message_text'] = 'Invalid data.'
#         response_data['message_debug'] = serializer.errors
#         return Response(response_data, status=status.HTTP_200_OK)

@api_view(["POST"])
def update_datacodemaster_byid(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Functional part is commented.',
        'message_data': [],
        'message_debug': debug
    }

    datacodeid = request.data.get('datacodeid', None)
    datacodename = request.data.get('datacodename', None)

    if not datacodeid:
        response_data['message_text'] = 'Data code ID is required.'
        return Response(response_data, status=status.HTTP_200_OK)

    if not datacodename:
        response_data['message_text'] = 'Data code name is required.'
        return Response(response_data, status=status.HTTP_200_OK)

    try:
        datacodemaster = Tbldatacodemaster.objects.get(datacodeid=datacodeid, datacodename=datacodename)
    except Tbldatacodemaster.DoesNotExist:
        response_data['message_text'] = 'Data code master not found.'
        return Response(response_data, status=status.HTTP_200_OK)

    serializer = DataCodeMasterSerializer(datacodemaster, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        response_data['message_code'] = 1000
        response_data['message_text'] = 'Data code master updated successfully.'
        response_data['message_data'] = serializer.data
        return Response(response_data, status=status.HTTP_200_OK)
    else:
        response_data['message_text'] = 'Invalid data.'
        response_data['message_debug'] = serializer.errors
        return Response(response_data, status=status.HTTP_200_OK)
    
 
########################### Get API's for Countries,States and Cities
@api_view(['POST'])
def get_all_countries(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    try:
        countries = TblCountries.objects.all()
        if not countries.exists():
            response_data['message_text'] = 'No countries found.'
        else:
            serializer = TblCountriesSerializer(countries, many=True)
            response_data['message_code'] = 1000
            response_data['message_text'] = 'Success'
            response_data['message_data'] = serializer.data
    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)


@api_view(['POST'])
def get_country_by_id(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    country_id = request.data.get('id', None)

    if not country_id:
        response_data['message_text'] = 'Country ID is required.'
        return Response(response_data, status=status.HTTP_200_OK)

    try:
        country = TblCountries.objects.get(id=country_id)
        serializer = TblCountriesSerializer(country)
        response_data['message_code'] = 1000
        response_data['message_text'] = 'Success'
        response_data['message_data'] = serializer.data
    except TblCountries.DoesNotExist:
        response_data['message_text'] = 'No country found for the given ID.'
    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)


@api_view(['POST'])
def get_all_states(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    try:
        states = TblStates.objects.all()
        serializer = TblStatesSerializer(states, many=True)
        response_data['message_code'] = 1000
        response_data['message_text'] = 'Success'
        response_data['message_data'] = serializer.data
    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)

#Using Nested Serailizer
# @api_view(['POST'])
# def get_states_by_country_id(request):
#     debug = []
#     response_data = {
#         'message_code': 999,
#         'message_text': 'Error occurred.',
#         'message_data': [],
#         'message_debug': debug
#     }

#     country_id = request.data.get('country_id', None)

#     if not country_id:
#         response_data['message_text'] = 'Country ID is required.'
#         return Response(response_data, status=status.HTTP_200_OK)

#     try:
#         states = TblStates.objects.filter(country=country_id)
        
#         if not states.exists():
#             response_data['message_text'] = 'No data found for the given country ID.'
#         else:
#             serializer = NestedTblStatesSerializer(states, many=True)
#             response_data['message_code'] = 1000
#             response_data['message_text'] = 'Success'
#             response_data['message_data'] = serializer.data

#     except Exception as e:
#         response_data['message_text'] = str(e)
#         debug.append(str(e))

#     return Response(response_data, status=status.HTTP_200_OK)

#Using Simple Serializers
@api_view(['POST'])
def get_states_by_country_id(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': {},
        'message_debug': debug
    }

    country_id = request.data.get('country_id', None)

    if not country_id:
        response_data['message_text'] = 'Country ID is required.'
        return Response(response_data, status=status.HTTP_200_OK)

    try:
        country = TblCountries.objects.filter(id=country_id).first()
        if not country:
            response_data['message_text'] = 'No country found for the given ID.'
            return Response(response_data, status=status.HTTP_200_OK)
        
        states = TblStates.objects.filter(country=country_id)
        
        if not states.exists():
            response_data['message_text'] = 'No states found for the given country ID.'
        else:
            country_serializer = TblCountriesSerializer(country)
            states_serializer = TblStatesSerializer(states, many=True)
            
            response_data['message_code'] = 1000
            response_data['message_text'] = 'Success'
            response_data['message_data'] = {
                'country': country_serializer.data,
                'states': states_serializer.data
            }

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)

@api_view(['POST'])
def get_state_by_id(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': {},
        'message_debug': debug
    }

    state_id = request.data.get('state_id', None)

    if not state_id:
        response_data['message_text'] = 'State ID is required.'
        return Response(response_data, status=status.HTTP_200_OK)

    try:
        state = TblStates.objects.filter(id=state_id).first()
        if not state:
            response_data['message_text'] = 'No state found for the given ID.'
            return Response(response_data, status=status.HTTP_200_OK)
        
        country = TblCountries.objects.filter(id=state.country_id).first()
        
        if not country:
            response_data['message_text'] = 'No country found for the given state\'s country ID.'
            return Response(response_data, status=status.HTTP_200_OK)
        
        country_serializer = TblCountriesSerializer(country)
        state_serializer = TblStatesSerializer(state)
        
        response_data['message_code'] = 1000
        response_data['message_text'] = 'Success'
        response_data['message_data'] = {
            'country': country_serializer.data,
            'state': state_serializer.data
        }

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)


@api_view(['POST'])
def get_cities_by_state_id(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': {},
        'message_debug': debug
    }

    state_id = request.data.get('state_id', None)

    if not state_id:
        response_data['message_text'] = 'State ID is required.'
        return Response(response_data, status=status.HTTP_200_OK)

    try:
        state = TblStates.objects.filter(id=state_id).first()
        if not state:
            response_data['message_text'] = 'No state found for the given ID.'
            return Response(response_data, status=status.HTTP_200_OK)
        
        country = TblCountries.objects.filter(id=state.country_id).first()
        cities = TblCities.objects.filter(state=state_id)
        
        if not cities.exists():
            response_data['message_text'] = 'No cities found for the given state ID.'
        else:
            country_serializer = TblCountriesSerializer(country)
            state_serializer = TblStatesSerializer(state)
            cities_serializer = TblCitiesSerializer(cities, many=True)
            
            response_data['message_code'] = 1000
            response_data['message_text'] = 'Success'
            response_data['message_data'] = {
                'country': country_serializer.data,
                'state': state_serializer.data,
                'cities': cities_serializer.data
            }

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)

@api_view(['POST'])
def get_city_by_id(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': {},
        'message_debug': debug
    }

    city_id = request.data.get('city_id', None)

    if not city_id:
        response_data['message_text'] = 'City ID is required.'
        return Response(response_data, status=status.HTTP_200_OK)

    try:
        city = TblCities.objects.filter(id=city_id).first()
        if not city:
            response_data['message_text'] = 'No city found for the given ID.'
            return Response(response_data, status=status.HTTP_200_OK)
        
        state = TblStates.objects.filter(id=city.state_id).first()
        if not state:
            response_data['message_text'] = 'No state found for the given city\'s state ID.'
            return Response(response_data, status=status.HTTP_200_OK)
        
        country = TblCountries.objects.filter(id=state.country_id).first()
        if not country:
            response_data['message_text'] = 'No country found for the given state\'s country ID.'
            return Response(response_data, status=status.HTTP_200_OK)

        country_serializer = TblCountriesSerializer(country)
        state_serializer = TblStatesSerializer(state)
        city_serializer = TblCitiesSerializer(city)
        
        response_data['message_code'] = 1000
        response_data['message_text'] = 'Success'
        response_data['message_data'] = {
            'country': country_serializer.data,
            'state': state_serializer.data,
            'city': city_serializer.data
        }

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)


@api_view(['POST'])
def get_cities_by_state_and_country(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': {},
        'message_debug': debug
    }

    state_id = request.data.get('state_id', None)
    country_id = request.data.get('country_id', None)

    if not state_id:
        response_data['message_text'] = 'State ID is required.'
        return Response(response_data, status=status.HTTP_200_OK)

    if not country_id:
        response_data['message_text'] = 'Country ID is required.'
        return Response(response_data, status=status.HTTP_200_OK)

    try:
        state = TblStates.objects.filter(id=state_id, country_id=country_id).first()
        if not state:
            response_data['message_text'] = 'No state found for the given state ID and country ID.'
            return Response(response_data, status=status.HTTP_200_OK)

        country = TblCountries.objects.filter(id=country_id).first()
        if not country:
            response_data['message_text'] = 'No country found for the given country ID.'
            return Response(response_data, status=status.HTTP_200_OK)

        cities = TblCities.objects.filter(state_id=state_id)
        if not cities.exists():
            response_data['message_text'] = 'No cities found for the given state ID.'
            return Response(response_data, status=status.HTTP_200_OK)

        country_serializer = TblCountriesSerializer(country)
        state_serializer = TblStatesSerializer(state)
        cities_serializer = TblCitiesSerializer(cities, many=True)

        response_data['message_code'] = 1000
        response_data['message_text'] = 'Success'
        response_data['message_data'] = {
            'country': country_serializer.data,
            'state': state_serializer.data,
            'cities': cities_serializer.data
        }

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)


##################################Subscription API's

def convert_to_epochvalue(date_time_str):
    formats = ["%Y-%m-%dT%H:%M", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d"]
    for fmt in formats:
        try:
            dt = datetime.strptime(date_time_str, fmt)
            return int(dt.timestamp()) 
        except ValueError:
            continue
    raise ValueError(f"Invalid date format: {date_time_str}. Expected formats: {formats}")

@api_view(["POST"])
def insert_doctor_subscription(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'An error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    data = request.data

    # Validate compulsory fields
    doctor_id = data.get('doctor_id')
    master_subscription_id = data.get('master_subscription_id')
    subscription_start_on = data.get('subscription_start_on')

    if not doctor_id or not master_subscription_id:
        response_data['message_text'] = 'doctor_id and master_subscription_id are required.'
        return Response(response_data, status=status.HTTP_400_BAD_REQUEST)

    # Convert subscription_start_on to epoch value if provided, otherwise use current date and time
    if subscription_start_on:
        try:
            subscription_start_on = convert_to_epochvalue(subscription_start_on)
            current_datetime = datetime.now()
            data['created_on'] = int(current_datetime.timestamp())
        except ValueError as e:
            response_data['message_text'] = str(e)
            return Response(response_data, status=status.HTTP_400_BAD_REQUEST)
    else:
        current_datetime = datetime.now()
        subscription_start_on = int(current_datetime.timestamp())
        data['created_on'] = subscription_start_on 

    # Determine subscription_end_on
    total_days = data.get('total_days')
    if not total_days:
        try:
            master_subscription = TblMasterSubscription.objects.get(pk=master_subscription_id)
            total_days = master_subscription.total_days
        except TblMasterSubscription.DoesNotExist:
            response_data['message_text'] = 'Invalid master_subscription_id. No such subscription found.'
            return Response(response_data, status=status.HTTP_400_BAD_REQUEST)

    subscription_end_on = subscription_start_on + total_days * 24 * 60 * 60 
    
    
    # Add the computed values to the data
    data['subscription_start_on'] = subscription_start_on
    data['subscription_end_on'] = subscription_end_on

    serializer = TblDoctorSubscriptionSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        response_data['message_code'] = 1000
        response_data['message_text'] = 'Doctor subscription details inserted successfully.'
        response_data['message_data'] = serializer.data
        return Response(response_data, status=status.HTTP_200_OK)
    else:
        response_data['message_text'] = 'Validation error.'
        response_data['message_data'] = serializer.errors
        return Response(response_data, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET"])
def get_all_master_subscriptions(request):
    try:
        subscriptions = TblMasterSubscription.objects.filter(is_deleted=0).order_by('master_subscription_id')
        if subscriptions.exists():
            serializer = TblMasterSubscriptionSerializer(subscriptions, many=True)
            response_data = {
                'message_code': 1000,
                'message_text': 'Successfully retrieved all master subscriptions.',
                'message_data': serializer.data
            }
        else:
            response_data = {
                'message_code': 999,
                'message_text': 'No records available.',
                'message_data': []
            }
        return Response(response_data, status=status.HTTP_200_OK)
    except Exception as e:
        response_data = {
            'message_code': 999,
            'message_text': f'An error occurred: {str(e)}',
            'message_data': []
        }
        return Response(response_data, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    



# @api_view(["POST"])
# def validate_subscription(request):
#     debug = []
#     response_data = {
#         'message_code': 999,
#         'message_text': 'An error occurred.',
#         'message_data': [],
#         'message_debug': debug
#     }

#     doctor_id = request.data.get('doctor_id')
#     if not doctor_id:
#         response_data['message_text'] = 'doctor_id is required.'
#         return Response(response_data, status=status.HTTP_400_BAD_REQUEST)

#     # Fetch the latest subscription record for the doctor by ordering by id
#     try:
#         latest_subscription = TblDoctorSubscription.objects.filter(
#             doctor_id=doctor_id,
#             subscription_status=0,
#             is_deleted=0
#         ).order_by('-doctor_subscription_id').first()
        
#         if not latest_subscription:
#             response_data['message_text'] = 'No active subscription found for this doctor.'
#             return Response(response_data, status=status.HTTP_404_NOT_FOUND)
        
#         # Get the current date and time (epoch value)
#         current_datetime = datetime.now()
#         current_datetime_epoch = int(current_datetime.timestamp())

#         # Convert epoch values to human-readable format without seconds
#         def epoch_to_date(epoch):
#             dt = datetime.fromtimestamp(epoch)
#             return dt.strftime('%Y-%m-%d %H:%M')

#         subscription_start_on_human = epoch_to_date(latest_subscription.subscription_start_on)
#         subscription_end_on_human = epoch_to_date(latest_subscription.subscription_end_on)
#         current_datetime_human = epoch_to_date(current_datetime_epoch)

#         # Check if the current time is within the subscription period
#         if latest_subscription.subscription_start_on <= current_datetime_epoch <= latest_subscription.subscription_end_on:
#             response_data['message_code'] = 1000
#             response_data['message_text'] = 'The subscription is valid.'
#         else:
#             response_data['message_code'] = 999
#             response_data['message_text'] = 'The subscription is not valid.'

#         response_data['message_data'] = {
#             'subscription_start_on': subscription_start_on_human,
#             'subscription_end_on': subscription_end_on_human,
#             'current_datetime': current_datetime_human
#         }
#         return Response(response_data, status=status.HTTP_200_OK)

#     except Exception as e:
#         response_data['message_text'] = str(e)
#         return Response(response_data, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(["POST"])
def validate_subscription(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'An error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    doctor_id = request.data.get('doctor_id')
    if not doctor_id:
        response_data['message_text'] = 'doctor_id is required.'
        return Response(response_data, status=status.HTTP_400_BAD_REQUEST)

    # Fetch the latest subscription record for the doctor by ordering by id
    try:
        latest_subscription = TblDoctorSubscription.objects.filter(
            doctor_id=doctor_id,
            subscription_status=0,
            is_deleted=0
        ).order_by('-doctor_subscription_id').first()
        
        if not latest_subscription:
            response_data['message_text'] = 'No active subscription found for this doctor.'
            return Response(response_data, status=status.HTTP_404_NOT_FOUND)
        
        # Get the current date and time (epoch value)
        current_datetime = datetime.now()
        current_datetime_epoch = int(current_datetime.timestamp())

        # Convert epoch values to human-readable format without seconds
        def epoch_to_date(epoch):
            dt = datetime.fromtimestamp(epoch)
            return dt.strftime('%Y-%m-%d %H:%M')

        subscription_start_on_human = epoch_to_date(latest_subscription.subscription_start_on)
        subscription_end_on_human = epoch_to_date(latest_subscription.subscription_end_on)
        current_datetime_human = epoch_to_date(current_datetime_epoch)

        # Check if the current time is within the subscription period
        if latest_subscription.subscription_start_on <= current_datetime_epoch <= latest_subscription.subscription_end_on:
            response_data['message_code'] = 1000
            response_data['message_text'] = 'The subscription is valid.'
        else:
            response_data['message_code'] = 999
            response_data['message_text'] = 'The subscription is not valid.'

        # Calculate remaining days
        remaining_days = (latest_subscription.subscription_end_on - current_datetime_epoch) // 86400  # 86400 seconds in a day

        response_data['message_data'] = {
            'subscription_start_on': subscription_start_on_human,
            'subscription_end_on': subscription_end_on_human,
            'current_datetime': current_datetime_human,
            'remaining_days':remaining_days
        }

        

        return Response(response_data, status=status.HTTP_200_OK)

    except Exception as e:
        response_data['message_text'] = str(e)
        return Response(response_data, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    

@api_view(["POST"])
def subscription_history(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'An error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    doctor_id = request.data.get('doctor_id')
    if not doctor_id:
        response_data['message_text'] = 'doctor_id is required.'
        return Response(response_data, status=status.HTTP_400_BAD_REQUEST)

    try:
        # Fetch the latest subscription record for the doctor by ordering by id
        latest_subscription = TblDoctorSubscription.objects.filter(
            doctor_id=doctor_id,
            subscription_status=0,
            is_deleted=0
        ).order_by('-doctor_subscription_id').first()
        
        # Count total subscription records for history
        subscription_count = TblDoctorSubscription.objects.filter(
            doctor_id=doctor_id
        ).count()

        if not latest_subscription:
            response_data['message_text'] = 'No active subscription found for this doctor.'
            response_data['message_data'] = {
                'subscription_history_count': subscription_count
            }
            return Response(response_data, status=status.HTTP_404_NOT_FOUND)

        current_datetime = datetime.now()
        current_datetime_epoch = int(current_datetime.timestamp())

        def epoch_to_date(epoch):
            dt = datetime.fromtimestamp(epoch)
            return dt.strftime('%Y-%m-%d %H:%M')

        subscription_start_on_human = epoch_to_date(latest_subscription.subscription_start_on)
        subscription_end_on_human = epoch_to_date(latest_subscription.subscription_end_on)
        current_datetime_human = epoch_to_date(current_datetime_epoch)

        # Determine if the subscription is currently active
        is_active = latest_subscription.subscription_start_on <= current_datetime_epoch <= latest_subscription.subscription_end_on
        status_text = 'active' if is_active else 'inactive'

        # Check if the current time is within the subscription period
        if is_active:
            response_data['message_code'] = 1000
            response_data['message_text'] = 'The subscription is valid.'
        else:
            response_data['message_code'] = 1001
            response_data['message_text'] = 'The subscription is not valid.'

        remaining_days = (latest_subscription.subscription_end_on - current_datetime_epoch) // 86400

        # Determine subscription type and paid amount if applicable
        if latest_subscription.master_subscription_id.master_subscription_id  in [1, 2]:
            subscription_type = 'Free Trial'
            subscription_paid_amount = 0
        else:
            subscription_type = 'Paid'
            subscription_paid_amount = latest_subscription.subscription_paid_amount
            
        response_data['message_data'] = {
            'subscription_start_on': subscription_start_on_human,
            'subscription_end_on': subscription_end_on_human,
            'current_datetime': current_datetime_human,
            'remaining_days': remaining_days,
            'status': status_text,
            'subscription_history_count': subscription_count,
            'subscription_type': subscription_type,
            'subscription_paid_amount': subscription_paid_amount

        }

        return Response(response_data, status=status.HTTP_200_OK)

    except Exception as e:
        response_data['message_text'] = str(e)
        return Response(response_data, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(["POST"])
def extend_doctor_subscription(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'An error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    data = request.data

    # Validate compulsory fields
    doctor_id = data.get('doctor_id')
    master_subscription_id = data.get('master_subscription_id')
    subscription_start_on = data.get('subscription_start_on')

    if not doctor_id or not master_subscription_id:
        response_data['message_text'] = 'doctor_id and master_subscription_id are required.'
        return Response(response_data, status=status.HTTP_400_BAD_REQUEST)

    # Convert subscription_start_on to epoch value if provided, otherwise use current date and time
    if subscription_start_on:
        try:
            subscription_start_on = convert_to_epochvalue(subscription_start_on)
            current_datetime = datetime.now()
            data['created_on'] = int(current_datetime.timestamp())
        except ValueError as e:
            response_data['message_text'] = str(e)
            return Response(response_data, status=status.HTTP_400_BAD_REQUEST)
    else:
        current_datetime = datetime.now()
        subscription_start_on = int(current_datetime.timestamp())
        data['created_on'] = subscription_start_on

    # Determine subscription_end_on
    total_days = data.get('total_days')
    if not total_days:
        try:
            master_subscription = TblMasterSubscription.objects.get(pk=master_subscription_id)
            total_days = master_subscription.total_days
        except TblMasterSubscription.DoesNotExist:
            response_data['message_text'] = 'Invalid master_subscription_id. No such subscription found.'
            return Response(response_data, status=status.HTTP_400_BAD_REQUEST)

    # Check if there is an active or valid subscription for the doctor
    existing_subscription = TblDoctorSubscription.objects.filter(
        doctor_id=doctor_id,
        subscription_status=0,  # Assuming 0 means active
        is_deleted=0,
        subscription_end_on__gte=int(current_datetime.timestamp())
    ).order_by('-doctor_subscription_id').first()

    if existing_subscription:
        # Calculate remaining days on the current subscription
        remaining_days = (existing_subscription.subscription_end_on - int(current_datetime.timestamp())) // 86400
        total_days += remaining_days

    # Set subscription_end_on based on total_days
    subscription_end_on = subscription_start_on + total_days * 86400  # 86400 seconds in a day

    # Add the computed values to the data
    data['subscription_start_on'] = subscription_start_on
    data['subscription_end_on'] = subscription_end_on

    # Create a new subscription record
    serializer = TblDoctorSubscriptionSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        response_data['message_code'] = 1000
        response_data['message_text'] = 'Doctor subscription details inserted successfully.'
        response_data['message_data'] = serializer.data
        return Response(response_data, status=status.HTTP_200_OK)
    else:
        response_data['message_text'] = 'Validation error.'
        response_data['message_data'] = serializer.errors
        return Response(response_data, status=status.HTTP_400_BAD_REQUEST)
    


############################CRM Project Related
############################################## Login  ######################
from django.forms.models import model_to_dict
@api_view(["POST"])
def login(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    username = request.data.get('username', None)
    password = request.data.get('password', None)

    if not username:
        response_data['message_text'] = 'Username is required.'
    elif not password:
        response_data['message_text'] = 'Password is required.'
    else:
        user = authenticate(username=username, password=password)
        if user:
            response_data['message_code'] = 1000
            response_data['message_text'] = 'Login successful.'
            user_data = model_to_dict(user)  # Convert user instance to dictionary
            response_data['message_data'] = user_data
        else:
            response_data['message_text'] = 'Invalid credentials'

    return Response(response_data, status=status.HTTP_200_OK)


########################### TableLead API's ##################
# @api_view(["POST"])
# def insert_lead(request):
#     debug = []
#     response_data = {
#         'message_code': 999,
#         'message_text': 'Error occurred.',
#         'message_data': [],
#         'message_debug': debug
#     }

#     try:
#         data = request.data.copy()
#         current_month_year = datetime.now().strftime("%Y-%m")
#         data['lead_month_year'] = current_month_year

#         # Convert current date and time to epoch for lead_date_time_stamp
#         current_epoch_time = int(datetime.now().timestamp())
#         data['lead_date_time_stamp'] = current_epoch_time

#         # Convert lead_dob to epoch if provided
#         lead_dob = data.get('lead_dob')
#         if lead_dob:
#             try:
#                 dt = datetime.strptime(lead_dob, "%Y-%m-%d")
#                 epoch = int(dt.timestamp())
#                 data['lead_dob'] = epoch
#             except ValueError as e:
#                 response_data['message_text'] = 'Invalid date format for lead_dob. It should be YYYY-MM-DD.'
#                 response_data['message_debug'].append(str(e))
#                 return Response(response_data, status=status.HTTP_200_OK)

#         serializer = TblLeadSerializer(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             response_data['message_code'] = 1000
#             response_data['message_text'] = 'Lead inserted successfully.'
#             response_data['message_data'] = serializer.data
#         else:
#             response_data['message_text'] = 'Invalid data.'
#             response_data['message_debug'] = serializer.errors

#     except Exception as e:
#         response_data['message_text'] = str(e)
#         debug.append(str(e))

#     return Response(response_data, status=status.HTTP_200_OK)

############################################## Insert Lead  ######################
@api_view(["POST"])
def insert_lead(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    try:
        data = request.data.copy()
        current_month_year = datetime.now().strftime("%Y-%m")
        data['lead_month_year'] = current_month_year

        # Convert current date and time to epoch for lead_date_time_stamp
        current_epoch_time = int(datetime.now().timestamp())
        data['lead_date_time_stamp'] = current_epoch_time

        # Function to convert datetime to epoch
        def convert_to_epoch(date_time_str):
            formats = ["%Y-%m-%dT%H:%M", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d"]
            for fmt in formats:
                try:
                    dt = datetime.strptime(date_time_str, fmt)
                    return int(dt.timestamp())
                except ValueError:
                    continue
            raise ValueError(f"Invalid date format: {date_time_str}. Expected formats: {formats}")

        # Convert lead_added_on to epoch if provided
        lead_added_on = data.get('lead_added_on')
        if lead_added_on:
            try:
                data['lead_added_on'] = convert_to_epoch(lead_added_on)
            except ValueError as e:
                response_data['message_text'] = str(e)
                response_data['message_debug'].append(str(e))
                return Response(response_data, status=status.HTTP_200_OK)

        serializer = TblLeadSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            response_data['message_code'] = 1000
            response_data['message_text'] = 'Lead inserted successfully.'
            response_data['message_data'] = serializer.data
        else:
            response_data['message_text'] = 'Invalid data.'
            response_data['message_debug'] = serializer.errors

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)



# @api_view(["POST"])
# def get_all_leads(request):
#     debug = []
#     response_data = {
#         'message_code': 999,
#         'message_text': 'Error occurred.',
#         'message_data': [],
#         'message_debug': debug
#     }

#     try:
#         leads = TblLead.objects.all()
#         serializer = TblLeadSerializer(leads, many=True)
#         lead_data = serializer.data

#         # Convert lead_dob from epoch to normal date format
#         for lead in lead_data:
#             lead_dob = lead.get('lead_dob')
#             if lead_dob:
#                 try:
#                     normal_date = datetime.fromtimestamp(lead_dob).strftime("%Y-%m-%d")
#                     lead['lead_dob'] = normal_date
#                 except Exception as e:
#                     debug.append(f"Error converting epoch to date for lead_id {lead['lead_id']}: {str(e)}")

#         response_data['message_code'] = 1000
#         response_data['message_text'] = 'Leads retrieved successfully.'
#         response_data['message_data'] = lead_data

#     except Exception as e:
#         response_data['message_text'] = str(e)
#         debug.append(str(e))

#     return Response(response_data, status=status.HTTP_200_OK)


############################################## Get All lead  ######################
@api_view(["POST"])
def get_all_leads(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    try:
        leads = TblLead.objects.all()
        serializer = TblLeadSerializer(leads, many=True)
        lead_data = serializer.data

        # Convert lead_dob and lead_added_on from epoch to normal date format
        for lead in lead_data:
            # Convert lead_dob
            lead_dob = lead.get('lead_dob')
            if lead_dob:
                try:
                    normal_date = datetime.fromtimestamp(lead_dob).strftime("%Y-%m-%d")
                    lead['lead_dob'] = normal_date
                except Exception as e:
                    debug.append(f"Error converting epoch to date for lead_id {lead['lead_id']}: {str(e)}")

            # Convert lead_added_on
            lead_added_on = lead.get('lead_added_on')
            if lead_added_on:
                try:
                    normal_date_time = datetime.fromtimestamp(lead_added_on).strftime("%Y-%m-%d %H:%M:%S")
                    lead['lead_added_on'] = normal_date_time
                except Exception as e:
                    debug.append(f"Error converting epoch to date and time for lead_id {lead['lead_id']}: {str(e)}")

        response_data['message_code'] = 1000
        response_data['message_text'] = 'Leads retrieved successfully.'
        response_data['message_data'] = lead_data

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)

# @api_view(["POST"])
# def get_lead_by_id(request):
#     debug = []
#     response_data = {
#         'message_code': 999,
#         'message_text': 'Error occurred.',
#         'message_data': [],
#         'message_debug': debug
#     }

#     try:
#         lead_id = request.data.get('lead_id')
#         if not lead_id:
#             response_data['message_text'] = 'Lead ID is required.'
#             return Response(response_data, status=status.HTTP_200_OK)

#         try:
#             lead = TblLead.objects.get(pk=lead_id)
#         except TblLead.DoesNotExist:
#             response_data['message_text'] = 'Lead not found.'
#             return Response(response_data, status=status.HTTP_200_OK)

#         serializer = TblLeadSerializer(lead)
#         lead_data = serializer.data

#         # Convert lead_dob from epoch to normal date format
#         lead_dob = lead_data.get('lead_dob')
#         if lead_dob:
#             try:
#                 normal_date = datetime.fromtimestamp(lead_dob).strftime("%Y-%m-%d")
#                 lead_data['lead_dob'] = normal_date
#             except Exception as e:
#                 debug.append(f"Error converting epoch to date for lead_id {lead_id}: {str(e)}")

#         response_data['message_code'] = 1000
#         response_data['message_text'] = 'Lead retrieved successfully.'
#         response_data['message_data'] = lead_data

#     except Exception as e:
#         response_data['message_text'] = str(e)
#         debug.append(str(e))

#     return Response(response_data, status=status.HTTP_200_OK)


############################################## Get all lead id  ######################
@api_view(["POST"])
def get_lead_by_id(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    try:
        lead_id = request.data.get('lead_id')
        if not lead_id:
            response_data['message_text'] = 'Lead ID is required.'
            return Response(response_data, status=status.HTTP_200_OK)

        try:
            lead = TblLead.objects.get(pk=lead_id)
        except TblLead.DoesNotExist:
            response_data['message_text'] = 'Lead not found.'
            return Response(response_data, status=status.HTTP_200_OK)

        serializer = TblLeadSerializer(lead)
        lead_data = serializer.data

        # Convert lead_dob from epoch to normal date format
        lead_dob = lead_data.get('lead_dob')
        if lead_dob:
            try:
                normal_date = datetime.fromtimestamp(lead_dob).strftime("%Y-%m-%d")
                lead_data['lead_dob'] = normal_date
            except Exception as e:
                debug.append(f"Error converting epoch to date for lead_id {lead_id}: {str(e)}")

        # Convert lead_added_on from epoch to normal date and time format
        lead_added_on = lead_data.get('lead_added_on')
        if lead_added_on:
            try:
                normal_date_time = datetime.fromtimestamp(lead_added_on).strftime("%Y-%m-%d %H:%M")
                lead_data['lead_added_on'] = normal_date_time
            except Exception as e:
                debug.append(f"Error converting epoch to date and time for lead_id {lead_id}: {str(e)}")

        response_data['message_code'] = 1000
        response_data['message_text'] = 'Lead retrieved successfully.'
        response_data['message_data'] = lead_data

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)

############################################## Get Update lead ######################
@api_view(["POST"])
def update_lead(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    try:
        lead_id = request.data.get('lead_id')
        if not lead_id:
            response_data['message_text'] = 'Lead ID is required.'
            return Response(response_data, status=status.HTTP_200_OK)

        try:
            lead = TblLead.objects.get(pk=lead_id)
        except TblLead.DoesNotExist:
            response_data['message_text'] = 'Lead not found.'
            return Response(response_data, status=status.HTTP_200_OK)

        data = request.data.copy()

        # Convert lead_dob to epoch if provided
        lead_dob = data.get('lead_dob')
        if lead_dob:
            try:
                dt = datetime.strptime(lead_dob, "%Y-%m-%d")
                epoch = int(dt.timestamp())
                data['lead_dob'] = epoch
            except ValueError as e:
                response_data['message_text'] = 'Invalid date format for lead_dob. It should be YYYY-MM-DD.'
                response_data['message_debug'].append(str(e))
                return Response(response_data, status=status.HTTP_200_OK)

        serializer = TblLeadSerializer(lead, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            response_data['message_code'] = 1000
            response_data['message_text'] = 'Lead updated successfully.'
            response_data['message_data'] = serializer.data
        else:
            response_data['message_text'] = 'Invalid data.'
            response_data['message_debug'] = serializer.errors

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)

############################################## Get lead by handler or by lead id ######################
# @api_view(["POST"])
# def get_leads_by_handler_or_by_id(request):
#     debug = []
#     response_data = {
#         'message_code': 999,
#         'message_text': 'Error occurred.',
#         'message_data': [],
#         'message_debug': debug
#     }

#     try:
#         lead_by_id = request.data.get('lead_by_id')
#         lead_handler_id = request.data.get('lead_handler_id')

#         if not lead_by_id and not lead_handler_id:
#             response_data['message_text'] = 'Lead by ID or Lead Handler ID is required.'
#             return Response(response_data, status=status.HTTP_200_OK)

#         if lead_by_id:
#             leads = TblLead.objects.filter(lead_by_id=lead_by_id)
#         elif lead_handler_id:
#             leads = TblLead.objects.filter(lead_handler_id=lead_handler_id)
#         else:
#             leads = TblLead.objects.none()

#         if not leads.exists():
#             response_data['message_text'] = 'No data found for given ID.'
#             return Response(response_data, status=status.HTTP_200_OK)

#         leads_data = []
#         for lead in leads:
#             lead_data = TblLeadSerializer(lead).data

#             # Convert lead_dob from epoch to date format
#             lead_dob = lead_data.get('lead_dob')
#             if lead_dob:
#                 try:
#                     dt = datetime.fromtimestamp(int(lead_dob))
#                     lead_data['lead_dob'] = dt.strftime("%Y-%m-%d")
#                 except ValueError as e:
#                     response_data['message_debug'].append(f"Invalid epoch value for lead_dob: {lead_dob}")

#             leads_data.append(lead_data)

#         response_data['message_code'] = 1000
#         response_data['message_text'] = 'Leads retrieved successfully.'
#         response_data['message_data'] = leads_data

#     except Exception as e:
#         response_data['message_text'] = str(e)
#         debug.append(str(e))

#     return Response(response_data, status=status.HTTP_200_OK)


@api_view(["POST"])
def get_leads_by_handler_or_by_id(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    try:
        lead_by_id = request.data.get('lead_by_id')
        lead_handler_id = request.data.get('lead_handler_id')

        special_ids = [2, 3, 5]

        if not lead_by_id and not lead_handler_id:
            response_data['message_text'] = 'Lead by ID or Lead Handler ID is required.'
            return Response(response_data, status=status.HTTP_200_OK)

        # Check if either ID is in the special list
        if (lead_by_id and int(lead_by_id) in special_ids) or (lead_handler_id and int(lead_handler_id) in special_ids):
            leads = TblLead.objects.all()
        elif lead_by_id:
            leads = TblLead.objects.filter(lead_by_id=lead_by_id)
        elif lead_handler_id:
            leads = TblLead.objects.filter(lead_handler_id=lead_handler_id)
        else:
            leads = TblLead.objects.none()

        if not leads.exists():
            response_data['message_text'] = 'No data found for given ID.'
            return Response(response_data, status=status.HTTP_200_OK)

        leads_data = []
        for lead in leads:
            lead_data = TblLeadSerializer(lead).data

            # Convert lead_dob from epoch to date format
            lead_dob = lead_data.get('lead_dob')
            if lead_dob:
                try:
                    dt = datetime.fromtimestamp(int(lead_dob))
                    lead_data['lead_dob'] = dt.strftime("%Y-%m-%d")
                except ValueError as e:
                    response_data['message_debug'].append(f"Invalid epoch value for lead_dob: {lead_dob}")

            leads_data.append(lead_data)

        response_data['message_code'] = 1000
        response_data['message_text'] = 'Leads retrieved successfully.'
        response_data['message_data'] = leads_data

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)



########################### Insert lead followp ##########################
@api_view(["POST"])
def insert_lead_followup(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    try:
        data = request.data.copy()

        # Check if lead_id, follow_up_by, and follow_up_user_id are provided
        lead_id = data.get('lead_id')
        follow_up_by = data.get('follow_up_by')
        follow_up_user_id = data.get('follow_up_user_id')

        if not lead_id:
            response_data['message_text'] = 'Lead ID is required.'
            return Response(response_data, status=status.HTTP_200_OK)

        if not follow_up_by:
            response_data['message_text'] = 'Follow Up By is required.'
            return Response(response_data, status=status.HTTP_200_OK)

        if not follow_up_user_id:
            response_data['message_text'] = 'Follow Up User ID is required.'
            return Response(response_data, status=status.HTTP_200_OK)

        # Function to convert datetime to epoch
        def convert_to_epoch(date_time_str):
            formats = ["%Y-%m-%dT%H:%M", "%Y-%m-%d %H:%M", "%Y-%m-%d"]
            for fmt in formats:
                try:
                    dt = datetime.strptime(date_time_str, fmt)
                    return int(dt.timestamp())
                except ValueError:
                    continue
            raise ValueError(f"Invalid date format: {date_time_str}. Expected formats: {formats}")

        # Convert follow_up_date_time_stamp to epoch if provided
        follow_up_date_time_stamp = data.get('follow_up_date_time_stamp')
        if follow_up_date_time_stamp:
            try:
                data['follow_up_date_time_stamp'] = convert_to_epoch(follow_up_date_time_stamp)
            except ValueError as e:
                response_data['message_text'] = str(e)
                response_data['message_debug'].append(str(e))
                return Response(response_data, status=status.HTTP_200_OK)

        # Convert next_follow_up_date_time_stamp to epoch if provided
        next_follow_up_date_time_stamp = data.get('next_follow_up_date_time_stamp')
        if next_follow_up_date_time_stamp:
            try:
                data['next_follow_up_date_time_stamp'] = convert_to_epoch(next_follow_up_date_time_stamp)
            except ValueError as e:
                response_data['message_text'] = str(e)
                response_data['message_debug'].append(str(e))
                return Response(response_data, status=status.HTTP_200_OK)

        # Assign current date and time to created_on and convert to epoch
        current_datetime = datetime.now()
        data['created_on'] = int(current_datetime.timestamp())

        serializer = TblLeadFollowUpSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            response_data['message_code'] = 1000
            response_data['message_text'] = 'Lead follow-up inserted successfully.'
            response_data['message_data'] = serializer.data
        else:
            response_data['message_text'] = 'Invalid data.'
            response_data['message_debug'] = serializer.errors

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)

############################################## Get Folloup by lead id  ######################
@api_view(["POST"])
def get_followups_by_lead_id(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    lead_id = request.data.get('lead_id', None)

    if not lead_id:
        response_data['message_text'] = 'Lead ID is required.'
        return Response(response_data, status=status.HTTP_200_OK)

    try:
        follow_ups = TblLeadFollowUp.objects.filter(lead_id=lead_id).order_by('-created_on')
        
        if not follow_ups.exists():
            response_data['message_text'] = 'No data found for given lead ID.'
        else:
            follow_up_list = []
            for follow_up in follow_ups:
                follow_up_data = TblLeadFollowUpSerializer(follow_up).data
                follow_up_data['follow_up_date_time_stamp'] = datetime.fromtimestamp(follow_up_data['follow_up_date_time_stamp']).strftime('%d-%m-%Y %H:%M:%S') if follow_up_data['follow_up_date_time_stamp'] else None
                follow_up_data['next_follow_up_date_time_stamp'] = datetime.fromtimestamp(follow_up_data['next_follow_up_date_time_stamp']).strftime('%d-%m-%Y %H:%M:%S') if follow_up_data['next_follow_up_date_time_stamp'] else None
                follow_up_list.append(follow_up_data)

            response_data['message_code'] = 1000
            response_data['message_text'] = 'Success'
            response_data['message_data'] = follow_up_list

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)

############################################## Get Folloup by user and app ######################
@api_view(['POST'])
def get_followups_by_user_and_app(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    user_id = request.data.get('user_id', None)
    app_id = request.data.get('app_id', None)

    if not user_id or not app_id:
        response_data['message_text'] = 'User ID and App ID are required.'
        return Response(response_data, status=status.HTTP_200_OK)

    try:
        current_timestamp = int(datetime.now().timestamp())
        follow_ups = TblLeadFollowUp.objects.filter(
            app_id=app_id,
            next_follow_up_date_time_stamp__gte=current_timestamp,
            is_deleted=0
        ).filter(
            Q(follow_up_user_id=user_id) | Q(follow_up_by=user_id)
        ).select_related('lead_id').order_by('-next_follow_up_date_time_stamp')[:10]

        if not follow_ups.exists():
            response_data['message_text'] = 'No data found for given user ID and app ID.'
        else:
            follow_up_list = []
            for follow_up in follow_ups:
                follow_up_data = TblLeadFollowUpSerializer(follow_up).data

                # Embed lead data directly into follow-up data
                lead_data = {
                    'lead_name': follow_up.lead_id.lead_name,
                    'lead_email': follow_up.lead_id.lead_email,
                    'lead_phone': follow_up.lead_id.lead_contact_no,
                    # Add other lead fields you need
                }
                follow_up_data.update(lead_data)

                # Format timestamp fields
                follow_up_data['follow_up_date_time_stamp'] = datetime.fromtimestamp(follow_up_data['follow_up_date_time_stamp']).strftime('%d-%m-%Y %H:%M:%S') if follow_up_data['follow_up_date_time_stamp'] else None
                follow_up_data['next_follow_up_date_time_stamp'] = datetime.fromtimestamp(follow_up_data['next_follow_up_date_time_stamp']).strftime('%d-%m-%Y %H:%M:%S') if follow_up_data['next_follow_up_date_time_stamp'] else None
                
                follow_up_list.append(follow_up_data)

            response_data['message_code'] = 1000
            response_data['message_text'] = 'Success'
            response_data['message_data'] = follow_up_list

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)

############################################## Get All Autorised user ######################
@api_view(['POST'])
def get_all_Authusers(request):
    try:
        users = AuthUser.objects.all()
        user_list = []

        for user in users:
            user_data = {
                'id': user.id,
                'username': user.username,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'email': user.email,
                'is_staff': user.is_staff,
                'is_active': user.is_active,
                'date_joined': user.date_joined.strftime('%Y-%m-%d %H:%M:%S'),
                # Add other fields you want to include
            }
            user_list.append(user_data)

        response_data = {
            'message_code': 1000,
            'message_text': 'Users fetched successfully.',
            'message_data': user_list
        }
    except Exception as e:
        response_data = {
            'message_code': 999,
            'message_text': f'Error fetching users. Error: {str(e)}',
            'message_data': []
        }

    return Response(response_data, status=status.HTTP_200_OK)




############################################## Insert Custom Fcm Device ######################
@api_view(['POST'])
def InsertCustomFcmDevice(request):
    if request.method == 'POST':
        serializer = CustomFCMDeviceSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            response_data = {
            "message_text": "Success",
            "message_code": 1000,
            "message_data": serializer.data
            }
            return Response(response_data, status=status.HTTP_201_CREATED)
        else:
            return Response({
                "message_text": "Failure",
                "message_code": 999,
                "message_data": serializer.errors
            }, status=status.HTTP_200_OK)


############################################## Insert Custom Fcm Device ######################
# from datetime import datetime, timedelta
# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from rest_framework import status

# @api_view(['GET'])
# def check_follow_up_reminders(request):
#     debug = []
#     response_data = {
#         'message_code': 999,
#         'message_text': 'Error occurred.',
#         'message_data': [],
#         'message_debug': debug
#     }

#     try:
#         # Calculate current local time -4 hours and 30 minutes, truncate seconds
#         current_time = datetime.now()
#         target_time = current_time + timedelta(hours=6, minutes=30)
#         target_time = target_time.replace(second=0, microsecond=0)
#         target_timestamp = int(target_time.timestamp())
#         print("Target Timestamp (Local):", target_timestamp)

#         # Query TblLeadFollowUp for matching follow-up timestamps
#         follow_ups = TblLeadFollowUp.objects.filter(
#             next_follow_up_date_time_stamp=target_timestamp, is_deleted=0
#         )

#         if follow_ups.exists():
#             reminder_messages = []

#             for follow_up in follow_ups:
#                 lead = follow_up.lead_id
#                 lead_name = lead.lead_name

#                 # Convert next_follow_up_date_time_stamp to local time and then to human-readable format
#                 next_follow_up_time = datetime.fromtimestamp(follow_up.next_follow_up_date_time_stamp).strftime("%Y-%m-%d %H:%M")
                
#                 message = f"Reminder: For Meeting with {lead_name} at {next_follow_up_time}"
#                 reminder_messages.append(message)

#             response_data['message_code'] = 1000
#             response_data['message_text'] = 'Reminders retrieved successfully.'
#             response_data['message_data'] = reminder_messages
#         else:
#             response_data['message_code'] = 999
#             response_data['message_text'] = 'Not any Reminders.'
#             response_data['message_data'] = []

#     except Exception as e:
#         response_data['message_text'] = str(e)
#         debug.append(str(e))

#     return Response(response_data, status=status.HTTP_200_OK)

# import firebase_admin
# from django.http import JsonResponse
# from django.views.decorators.csrf import csrf_exempt
# from firebase_admin import credentials, messaging, initialize_app
# from django.http import HttpResponse





# def send_custom_fcm_message(request):
#     """
#     View to send a custom FCM message to all devices.
#     """
#     devices = CustomFCMDevice.objects.all()
#     sent_count = 0
#     failed_count = 0

#     # Check if Firebase Admin SDK is already initialized, if not, initialize it
#     if not firebase_admin._apps:
#         # Initialize Firebase Admin SDK
#         cred = credentials.Certificate('serviceAccountKey.json')
#         firebase_admin.initialize_app(cred)
        
    
#     for device in devices:
#         if device.registration_id:  # Ensure the registration_id is not empty
#             print(device.registration_id)
#             try:
#                 data_message = {"url": "http://127.0.0.1:8000/notification/" }
    
#                 notification = messaging.Notification(
#                     title= "hi all",
#                     body= "great match!",
#                     image= "https://images.pexels.com/photos/757889/pexels-photo-757889.jpeg?auto=compress&cs=tinysrgb&w=1260&h=750&dpr=1.jpg"
#                 )
                
#                 # Create the message with the token for each device
#                 message = messaging.Message(
#                     data = data_message ,
#                     notification=notification,
#                     token=device.registration_id
#                 )
                
#                 # Send the message
#                 messaging.send(message)
#                 sent_count += 1
#             except Exception as e:
#                 print(f"Failed to send message to device {device.device_id}: {e}")
#                 failed_count += 1
#         else:
#             print(f"Device {device.device_id} has an invalid registration_id.")
#             failed_count += 1

#     return HttpResponse(f'Successfully sent custom FCM message to {sent_count} devices, failed to send to {failed_count} devices.')

# import json
# @csrf_exempt
# def send_custom_fcm_message(request):
#     """
#     View to send a custom FCM message to all devices.
#     """
#     if request.method != 'POST':
#         return JsonResponse({'message_code': 405, 'message_text': 'Only POST requests are allowed'}, status=405)
    
#     try:
#         data = json.loads(request.body)
#         title = data.get('title')
#         body = data.get('body')
#         image = data.get('image', None)  # Make image optional
#     except json.JSONDecodeError:
#         return JsonResponse({'message_code': 999, 'message_text': 'Invalid JSON data in the request'}, status=400)

#     if not title or not body:
#         return JsonResponse({'message_code': 999, 'message_text': 'Missing title or body in the request'}, status=400)

#     devices = CustomFCMDevice.objects.exclude(registration_id__isnull=True).exclude(registration_id__exact='')
#     sent_count = 0
#     failed_count = 0
#     messages = []

#     # Check if Firebase Admin SDK is already initialized, if not, initialize it
#     if not firebase_admin._apps:
#         cred = credentials.Certificate('serviceAccountKey.json')
#         firebase_admin.initialize_app(cred)

#     data_message = {"url": "http://127.0.0.1:8000/notification/"}
#     notification = messaging.Notification(title=title, body=body, image=image) if image else messaging.Notification(title=title, body=body)

#     for device in devices:
#         try:
#             # Create the message with the token for each device
#             message = messaging.Message(
#                 data=data_message,
#                 notification=notification,
#                 token=device.registration_id
#             )
            
#             # Send the message
#             messaging.send(message)
#             sent_count += 1
#             messages.append({'device_id': device.device_id, 'status': 'sent'})
#         except Exception as e:
#             print(f"Failed to send message to device {device.device_id}: {e}")
#             failed_count += 1
#             messages.append({'device_id': device.device_id, 'status': 'failed', 'error': str(e)})

#     response_data = {
#         'message_code': 1000,
#         'message_text': 'success',
#         'message_data': {
#             'sent_count': sent_count,
#             'failed_count': failed_count,
#             'messages': messages
#         }
#     }

#     return JsonResponse(response_data)



@api_view(['GET'])
def check_follow_up_reminders(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    try:
        # Calculate current local time +6 hours and 30 minutes, truncate seconds
        current_time = datetime.now()
        target_time = current_time + timedelta(hours=6, minutes=30)
        target_time = target_time.replace(second=0, microsecond=0)
        target_timestamp = int(target_time.timestamp())
        print("Target Timestamp (Local):", target_timestamp)
        
        
        target_time2 = current_time + timedelta(hours=5, minutes=45)
        target_time2 = target_time2.replace(second=0, microsecond=0)
        target_timestamp2 = int(target_time2.timestamp())
        print("Target Timestamp (Local):", target_timestamp2)
    
        # # Query TblLeadFollowUp for matching follow-up timestamps
        # follow_ups = TblLeadFollowUp.objects.filter(
        #     next_follow_up_date_time_stamp=target_timestamp, is_deleted=0 , next_follow_up_method=1
        # )
        
        # Query TblLeadFollowUp for matching follow-up timestamps
        # Query TblLeadFollowUp for matching follow-up timestamps
        follow_ups = TblLeadFollowUp.objects.filter(
            Q(next_follow_up_method=1, next_follow_up_date_time_stamp=target_timestamp) |
            Q(~Q(next_follow_up_method=1), next_follow_up_date_time_stamp=target_timestamp2),
            is_deleted=0
        )

        if follow_ups.exists():
            reminder_messages = []
            sent_count = 0
            failed_count = 0
            messages = []

            # Check if Firebase Admin SDK is already initialized, if not, initialize it
            if not firebase_admin._apps:
                cred = credentials.Certificate('serviceAccountKey.json')
                firebase_admin.initialize_app(cred)

            data_message = {"url": "https://drishtis.app/Doctorcrm/notification/"}

            for follow_up in follow_ups:
                lead = follow_up.lead_id
                lead_name = lead.lead_name
                next_follow_up_method = follow_up.next_follow_up_method
                # Determine the method description using if-else conditions
                if next_follow_up_method == 1:
                    method_description = "Face to Face"
                elif next_follow_up_method == 2:
                    method_description = "Phone Call"
                elif next_follow_up_method == 3:
                    method_description = "WhatsApp Message"
                elif next_follow_up_method == 4:
                    method_description = "Email"
                elif next_follow_up_method == 5:
                    method_description = "SMS"
                elif next_follow_up_method == 6:
                    method_description = "Video/Conference Call"
                else:
                    method_description = "Unknown Method"

                # Convert next_follow_up_date_time_stamp to local time and then to human-readable format
                # next_follow_up_time = datetime.fromtimestamp(follow_up.next_follow_up_date_time_stamp).strftime("%Y-%m-%d %H:%M")

                message = f"Reminder: For Meeting with {lead_name} via {method_description}"
                reminder_messages.append(message)

                # Get lead handler's registration ID from CustomFCMDevice
                handler_id = lead.lead_handler_id
                devices = CustomFCMDevice.objects.filter(userId=handler_id, active=True)

                notification = messaging.Notification(title="Reminder", body=message)

                for device in devices:
                    try:
                        # Create the message with the token for each device
                        fcm_message = messaging.Message(
                            data=data_message,
                            notification=notification,
                            token=device.registration_id
                        )
                        
                        CFMData={
                            "userId": handler_id,
                            "fcm_token": device.registration_id,
                            "notification_title":"Reminder",
                            "notification_body": message,
                            "notification_action": "www.google.com",
                            "notification_send": current_time,
                            "notification_delivered":current_time,
                            "notification_status":'1'
                        }
                        
                        serializer = NotificationCRMSerializer(data=CFMData)
                        if serializer.is_valid():
                            serializer.save()
            
                        # Send the message
                        messaging.send(fcm_message)
                        sent_count += 1
                        messages.append({'device_id': device.device_id, 'status': 'sent'})
                    except Exception as e:
                        print(f"Failed to send message to device {device.device_id}: {e}")
                        failed_count += 1
                        messages.append({'device_id': device.device_id, 'status': 'failed', 'error': str(e)})

            response_data['message_code'] = 1000
            response_data['message_text'] = 'Reminders retrieved and notifications sent successfully.'
            response_data['message_data'] = reminder_messages
            response_data['message_debug'] = {
                'sent_count': sent_count,
                'failed_count': failed_count,
                'messages': messages
            }
        else:
            response_data['message_code'] = 999
            response_data['message_text'] = 'No reminders.'
            response_data['message_data'] = []

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)




################################## Insert Notification #####################################
@api_view(['POST'])
def insert_notification(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    try:
        data = request.data.copy()

        serializer = NotificationCRMSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            response_data['message_code'] = 1000
            response_data['message_text'] = 'Notification inserted successfully.'
            response_data['message_data'] = serializer.data
        else:
            response_data['message_text'] = 'Invalid data.'
            response_data['message_debug'] = serializer.errors

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)


################################## Get Notification #####################################
@api_view(['POST'])
def get_notifications_by_user_id(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': {},
        'message_debug': debug
    }

    user_id = request.data.get('userId', None)

    if not user_id:
        response_data['message_text'] = 'User ID is required.'
        return Response(response_data, status=status.HTTP_200_OK)

    try:
        user = AuthUser.objects.filter(id=user_id).first()
        if not user:
            response_data['message_text'] = 'No user found for the given ID.'
            return Response(response_data, status=status.HTTP_200_OK)
        
        notifications = NotificationCRM.objects.filter(userId=user_id)

        if not notifications.exists():
            response_data['message_text'] = 'No notifications found for the given user ID.'
        else:
            notifications_serializer = NotificationCRMSerializer(notifications, many=True)
            
            response_data['message_code'] = 1000
            response_data['message_text'] = 'Success'
            response_data['message_data'] = notifications_serializer.data

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)

################################## Update Notification #####################################
@api_view(['POST'])
def update_notification(request):
    current_time = datetime.now()
    notification_id = request.data.get('notification_id')
    if notification_id:
        try:
            notification = NotificationCRM.objects.get(notification_id=notification_id)
            notification.notification_status = '2'
            notification.notification_read = current_time
            notification.save()
            
            serializer = NotificationCRMSerializer(notification)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except NotificationCRM.DoesNotExist:
            return Response({"error": "Notification not found"}, status=status.HTTP_404_NOT_FOUND)
    else:
        return Response({"error": "Notification ID not provided"}, status=status.HTTP_400_BAD_REQUEST)



#############################API for counts and details of tbllead and tbllead-followup

@api_view(['POST'])
def get_crmuser_details(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    lead_by_id = request.data.get('lead_by_id', None)
    lead_handler_id = request.data.get('lead_handler_id', None)

    if not lead_by_id and not lead_handler_id:
        response_data['message_text'] = 'Please provide either lead_by_id or lead_handler_id.'
        return Response(response_data, status=status.HTTP_200_OK)

    try:
        # Filter leads by lead_by_id or lead_handler_id
        if lead_by_id:
            leads = TblLead.objects.filter(lead_by_id=lead_by_id, is_deleted=0)
        elif lead_handler_id:
            leads = TblLead.objects.filter(lead_handler_id=lead_handler_id, is_deleted=0)

        # Count the total number of leads
        total_leads_count = leads.count()

        # Now get the follow-up count for each lead
        lead_followup_data = []
        for lead in leads:
            followup_count = TblLeadFollowUp.objects.filter(lead_id=lead.lead_id, is_deleted=0).count()

            lead_followup_data.append({
                'lead_id': lead.lead_id,
                'lead_name': lead.lead_name,
                'followup_count': followup_count
            })

        # Update response data for success
        response_data['message_code'] = 1000
        response_data['message_text'] = 'Success'
        response_data['message_data'] = {
            'total_leads_count': total_leads_count,
            'lead_followup_details': lead_followup_data
        }

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)



#####################Api of Deal Module
@api_view(['POST'])
def get_deal_categories(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    try:
        # Fetch all categories with is_deleted=0
        categories = tblDealsCategories.objects.filter(is_deleted=0)

        # Check if any categories are found
        if not categories.exists():
            response_data['message_code'] = 999
            response_data['message_text'] = 'No deal categories found'
            return Response(response_data, status=status.HTTP_200_OK)

        # Serialize the data
        serializer = TblDealsCategoriesSerializer(categories, many=True)

        # Update response data for success
        response_data['message_code'] = 1000
        response_data['message_text'] = 'Success'
        response_data['message_data'] = serializer.data


    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)


@api_view(['POST'])
def insert_deal_and_publish_details(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    deal_data = request.data.get('deal', {})
    publish_data = request.data.get('publish', {})

     # Validate that all required fields are provided
    if not deal_data or not publish_data:
        response_data['message_text'] = 'Deal Data and Publish Data are required.'
        debug.append('Missing required fields.')
        return Response(response_data, status=status.HTTP_200_OK)
    # Assign current date and time to created_on and convert to epoch
    current_datetime = datetime.now()
    deal_data['created_on'] = int(current_datetime.timestamp())
    publish_data['created_on'] = int(current_datetime.timestamp())

    # Validate and process deal data
    try:
        deal_serializer = TblDealsSerializer(data=deal_data)
        if deal_serializer.is_valid():
            deal_instance = deal_serializer.save()

            deal_id = deal_instance.Deal_id

            # Handle Mobile and Web image URLs
            mobile_image_url = deal_data.get('DealContentURL_forMobile', '')
            web_image_url = deal_data.get('DealContentURL_forWeb', '')

            # Get the extension only if provided, otherwise don't set it
            if mobile_image_url:
                mobile_extension = mobile_image_url.split('.')[-1] if '.' in mobile_image_url else ''
                deal_instance.DealContentURL_forMobile = f"{deal_id}_M.{mobile_extension}"

            if web_image_url:
                web_extension = web_image_url.split('.')[-1] if '.' in web_image_url else ''
                deal_instance.DealContentURL_forWeb = f"{deal_id}_W.{web_extension}"

            # Save the updated URLs to the deal
            deal_instance.save()

            # Validate and process publish data
            try:
                def convert_to_epoch(date_time_str):
                    formats = ["%Y-%m-%dT%H:%M", "%Y-%m-%d %H:%M", "%Y-%m-%d"]
                    for fmt in formats:
                        try:
                            dt = datetime.strptime(date_time_str, fmt)
                            return int(dt.timestamp())
                        except ValueError:
                            continue
                    raise ValueError(f"Invalid date format: {date_time_str}. Expected formats: {formats}")

                # Convert dates to epoch format
                publish_data['PublishedOn'] = convert_to_epoch(publish_data.get('PublishedOn', ''))
                publish_data['ExpiryOn'] = convert_to_epoch(publish_data.get('ExpiryOn', ''))

                # Associate the deal_id with publish data
                publish_data['Deal_id'] = deal_id

                publish_serializer = TblDealPublishSerializer(data=publish_data)
                if publish_serializer.is_valid():
                    publish_instance = publish_serializer.save()
                    publish_id = publish_instance.DealPublish_id  # Get publish id after saving

                    # Success response
                    response_data['message_code'] = 1000
                    response_data['message_text'] = 'Success'
                    response_data['message_data'] = {
                        'deal_id': deal_id,
                        'mobile_url': deal_instance.DealContentURL_forMobile,
                        'web_url': deal_instance.DealContentURL_forWeb,
                        'publish_id':publish_id
                    }
                else:
                    response_data['message_text'] = publish_serializer.errors
                    debug.append('Publish data validation error.')
            except Exception as e:
                response_data['message_text'] = str(e)
                debug.append(str(e))
        else:
            response_data['message_text'] = deal_serializer.errors
            debug.append('Deal data validation error.')

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)



# @api_view(['POST'])
# def insert_deal_category_links(request):
#     debug = []
#     response_data = {
#         'message_code': 999,
#         'message_text': 'Error occurred.',
#         'message_data': [],
#         'message_debug': debug
#     }

#     # Get data from request
#     deal_id = request.data.get('deal_id')
#     publish_id = request.data.get('publish_id')
#     deal_category_ids = request.data.get('deal_category_ids', [])

#      # Validate that all required fields are provided
#     if not deal_id or not publish_id or not deal_category_ids:
#         response_data['message_text'] = 'All fields (deal_id, publish_id, deal_category_ids) are required.'
#         debug.append('Missing required fields.')
#         return Response(response_data, status=status.HTTP_200_OK)

#     # Assign current date and time to created_on
#     current_datetime = datetime.now()
#     created_on_epoch = int(current_datetime.timestamp())

#     try:
#         # Loop through each category ID
#         for category_id in deal_category_ids:
#             # Prepare data for each deal category link
#             link_data = {
#                 'Deal_id': deal_id,
#                 'DealPublish_id': publish_id,
#                 'DealCategory_id': int(category_id),
#                 'created_on': created_on_epoch,
#             }

#             # Validate and save the deal category link
#             link_serializer = TblDealCategoryLinkSerializer(data=link_data)
#             if link_serializer.is_valid():
#                 link_serializer.save()
#             else:
#                 response_data['message_text'] = link_serializer.errors
#                 debug.append('Category link validation error.')
#                 return Response(response_data, status=status.HTTP_400_BAD_REQUEST)

#         # Success response
#         response_data['message_code'] = 1000
#         response_data['message_text'] = 'Deal category links created successfully.'
#         response_data['message_data'] = {
#             'deal_id': deal_id,
#             'publish_id': publish_id,
#             'linked_categories': deal_category_ids
#         }

#     except Exception as e:
#         response_data['message_text'] = str(e)
#         debug.append(str(e))

#     return Response(response_data, status=status.HTTP_200_OK)
@api_view(['POST'])
def insert_deal_category_links(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    # Get data from request
    deal_id = request.data.get('deal_id')
    publish_id = request.data.get('publish_id')
    deal_category_ids = request.data.get('deal_category_ids', [])

    # Validate that all required fields are provided
    if not deal_id or not publish_id or not deal_category_ids:
        response_data['message_text'] = 'All fields (deal_id, publish_id, deal_category_ids) are required.'
        debug.append('Missing required fields.')
        return Response(response_data, status=status.HTTP_200_OK)

    # Assign current date and time to created_on
    current_datetime = datetime.now()
    created_on_epoch = int(current_datetime.timestamp())
    already_connected_categories = []

    try:
        # Loop through each category ID
        for category_id in deal_category_ids:
            # Check if the link already exists
            existing_link = tblDealCategoryLink.objects.filter(
                Deal_id=deal_id,
                DealCategory_id=category_id,
                is_deleted=0  # Assuming is_deleted=0 for active links
            ).exists()

            if existing_link:
                already_connected_categories.append(category_id)
                continue  # Skip to the next category if already connected

            # Prepare data for each new deal category link
            link_data = {
                'Deal_id': deal_id,
                'DealPublish_id': publish_id,
                'DealCategory_id': int(category_id),
                'created_on': created_on_epoch,
            }

            # Validate and save the deal category link
            link_serializer = TblDealCategoryLinkSerializer(data=link_data)
            if link_serializer.is_valid():
                link_serializer.save()
            else:
                response_data['message_text'] = link_serializer.errors
                debug.append('Category link validation error.')
                return Response(response_data, status=status.HTTP_400_BAD_REQUEST)

        # Prepare the success response
        response_data['message_code'] = 1000
        if already_connected_categories:
            response_data['message_text'] = 'Some categories were already connected. New links created for remaining categories.'
            response_data['message_data'] = {
                'deal_id': deal_id,
                'publish_id': publish_id,
                'linked_categories': [cat_id for cat_id in deal_category_ids if cat_id not in already_connected_categories],
                'already_connected_categories': already_connected_categories
            }
        else:
            response_data['message_text'] = 'All deal category links created successfully.'
            response_data['message_data'] = {
                'deal_id': deal_id,
                'publish_id': publish_id,
                'linked_categories': deal_category_ids
            }

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)


@api_view(['GET'])
def get_active_deals(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    try:
        current_timestamp = int(datetime.now().timestamp())  # Get current timestamp

        # Filter deals where the current date is between PublishedOn and ExpiryOn
        active_deals = tblDealPublish.objects.filter(
            PublishedOn__lte=current_timestamp,
            ExpiryOn__gte=current_timestamp,
            DealStatus=1,
            is_deleted=0
        ).select_related('Deal_id').order_by('-Deal_id')   # Select related deal

        # Check if any active deals are found
        if not active_deals.exists():
            response_data['message_code'] = 999
            response_data['message_text'] = 'No active deals found'
            return Response(response_data, status=status.HTTP_200_OK)

        # Prepare response data
        deals_data = []
        for deal_publish in active_deals:
            deal = deal_publish.Deal_id

            # Format PublishedOn and ExpiryOn dates to dd-mm-yyyy
            publish_date = datetime.fromtimestamp(deal_publish.PublishedOn).strftime('%d-%m-%Y')
            expiry_date = datetime.fromtimestamp(deal_publish.ExpiryOn).strftime('%d-%m-%Y')

            # Calculate remaining days until expiry
            remaining_days = (deal_publish.ExpiryOn - current_timestamp) // (24 * 60 * 60)  # Days remaining

            # Serialize deal data and add additional info
            deal_data = TblDealsSerializer(deal).data
            deal_data['PublishDate'] = publish_date
            deal_data['ExpiryDate'] = expiry_date
            deal_data['RemainingDays'] = remaining_days

            # Append to final data list
            deals_data.append(deal_data)

        # Update response data for success
        response_data['message_code'] = 1000
        response_data['message_text'] = 'Active Deal Featched Successfully'
        response_data['message_data'] = deals_data

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)


# @api_view(['POST'])
# def get_deal_details_by_deal_id(request):
#     debug = []
#     response_data = {
#         'message_code': 999,
#         'message_text': 'Error occurred.',
#         'message_data': [],
#         'message_debug': debug
#     }

#     try:
#         # Get deal_id from the request body
#         deal_id = request.data.get('deal_id')
#         if not deal_id:
#             response_data['message_text'] = 'deal_id is required.'
#             return Response(response_data, status=status.HTTP_400_BAD_REQUEST)

#         current_timestamp = int(datetime.now().timestamp())  # Get current timestamp

#         # Filter to get the latest published deal for the given deal_id
#         latest_deal = (
#             tblDealPublish.objects.filter(
#                 Deal_id=deal_id,
#                 is_deleted=0
#             )
#             .order_by('-DealPublish_id')  # Order by Publish_id to get the latest record
#             .first()  # Get the latest record
#         )

#         # Check if the deal is found
#         if not latest_deal:
#             response_data['message_code'] = 999
#             response_data['message_text'] = 'No deal found with the given ID'
#             return Response(response_data, status=status.HTTP_200_OK)

#         # Format PublishedOn and ExpiryOn dates to dd-mm-yyyy
#         publish_date = datetime.fromtimestamp(latest_deal.PublishedOn).strftime('%d-%m-%Y')
#         expiry_date = datetime.fromtimestamp(latest_deal.ExpiryOn).strftime('%d-%m-%Y')
#         # Calculate remaining days until expiry
#         remaining_days = (latest_deal.ExpiryOn - current_timestamp) // (24 * 60 * 60)  # Days remaining

#         # Determine the status of the deal
#         if latest_deal.ExpiryOn >= current_timestamp:
#             status_message = 'active'
#         else:
#             status_message = 'expired'

#         # Prepare response data for the latest deal
#         deal_data = TblDealsSerializer(latest_deal.Deal_id).data
#         deal_data['PublishDate'] = publish_date
#         deal_data['ExpiryDate'] = expiry_date
#         deal_data['RemainingDays'] = remaining_days
#         deal_data['Status'] = status_message

#         # Update response data for success
#         response_data['message_code'] = 1000
#         response_data['message_text'] = 'Deal details fetched successfully'
#         response_data['message_data'] = deal_data

#     except Exception as e:
#         response_data['message_text'] = str(e)
#         debug.append(str(e))

#     return Response(response_data, status=status.HTTP_200_OK)
@api_view(['POST'])
def get_deal_details_by_deal_id(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    try:
        # Get deal_id from the request body
        deal_id = request.data.get('deal_id')
        if not deal_id:
            response_data['message_text'] = 'deal_id is required.'
            return Response(response_data, status=status.HTTP_400_BAD_REQUEST)

        current_timestamp = int(datetime.now().timestamp())  # Get current timestamp

        # Filter to get the latest published deal for the given deal_id
        latest_deal = (
            tblDealPublish.objects.filter(
                Deal_id=deal_id,
                is_deleted=0
            )
            .order_by('-DealPublish_id')  # Order by Publish_id to get the latest record
            .first()  # Get the latest record
        )

        # Check if the deal is found
        if not latest_deal:
            response_data['message_code'] = 999
            response_data['message_text'] = 'No deal found with the given ID'
            return Response(response_data, status=status.HTTP_200_OK)

        # Format PublishedOn and ExpiryOn dates to dd-mm-yyyy
        publish_date = datetime.fromtimestamp(latest_deal.PublishedOn).strftime('%d-%m-%Y')
        expiry_date = datetime.fromtimestamp(latest_deal.ExpiryOn).strftime('%d-%m-%Y')
        # Calculate remaining days until expiry
        remaining_days = (latest_deal.ExpiryOn - current_timestamp) // (24 * 60 * 60)  # Days remaining

        # Determine the status of the deal
        if latest_deal.ExpiryOn >= current_timestamp:
            status_message = 'active'
        else:
            status_message = 'expired'

        # Prepare response data for the latest deal
        deal_data = TblDealsSerializer(latest_deal.Deal_id).data
        deal_data['Publish_id'] = latest_deal.DealPublish_id
        deal_data['PublishDate'] = publish_date
        deal_data['ExpiryDate'] = expiry_date
        deal_data['RemainingDays'] = remaining_days+1
        deal_data['Status'] = status_message

        # Fetch deal category IDs linked to the deal
        category_links = tblDealCategoryLink.objects.filter(Deal_id=latest_deal.Deal_id, is_deleted=0)
        deal_category_ids = [link.DealCategory_id.DealCategory_id for link in category_links]

        # Add deal category IDs to the deal data
        deal_data['DealCategoryIDs'] = deal_category_ids

        # Update response data for success
        response_data['message_code'] = 1000
        response_data['message_text'] = 'Deal details fetched successfully'
        response_data['message_data'] = deal_data

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)



@api_view(['POST'])
def update_deal(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    try:
        deal_id = request.data.get('Deal_id')
        if not deal_id:
            response_data['message_text'] = 'Deal_id is required'
            return Response(response_data, status=status.HTTP_200_OK)

        # Fetch the deal instance by Deal_id
        try:
            deal = tblDeals.objects.get(Deal_id=deal_id, is_deleted=0)
        except tblDeals.DoesNotExist:
            response_data['message_text'] = 'Deal not found'
            return Response(response_data, status=status.HTTP_200_OK)

        # Update the deal with the data from the request
        serializer = TblDealsSerializer(deal, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save(last_modified_on=int(datetime.now().timestamp()))
            response_data['message_code'] = 1000
            response_data['message_text'] = 'Deal updated successfully'
            response_data['message_data'] = serializer.data
        else:
            response_data['message_text'] = 'Invalid data provided'
            response_data['message_debug'] = serializer.errors
            return Response(response_data, status=status.HTTP_200_OK)

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)


@api_view(['POST'])
def insert_publish_details(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    publish_data = request.data.get('publish', {})

    # Validate that required fields are provided
    if not publish_data:
        response_data['message_text'] = 'Publish Data is required.'
        debug.append('Missing required fields.')
        return Response(response_data, status=status.HTTP_200_OK)

    # Assign current date and time to created_on and convert to epoch
    current_datetime = datetime.now()
    publish_data['created_on'] = int(current_datetime.timestamp())

    # Validate and process publish data
    try:
        # Convert dates to epoch format
        def convert_to_epoch(date_time_str):
            formats = ["%Y-%m-%dT%H:%M", "%Y-%m-%d %H:%M", "%Y-%m-%d"]
            for fmt in formats:
                try:
                    dt = datetime.strptime(date_time_str, fmt)
                    return int(dt.timestamp())
                except ValueError:
                    continue
            raise ValueError(f"Invalid date format: {date_time_str}. Expected formats: {formats}")

        # Convert publish dates
        publish_data['PublishedOn'] = convert_to_epoch(publish_data.get('PublishedOn', ''))
        publish_data['ExpiryOn'] = convert_to_epoch(publish_data.get('ExpiryOn', ''))

        # Check for the Deal_id field
        if 'Deal_id' not in publish_data:
            response_data['message_text'] = 'Deal ID is required.'
            debug.append('Missing Deal ID.')
            return Response(response_data, status=status.HTTP_200_OK)

        # Create and save publish details
        publish_serializer = TblDealPublishSerializer(data=publish_data)
        if publish_serializer.is_valid():
            publish_instance = publish_serializer.save()
            publish_id = publish_instance.DealPublish_id  # Get publish id after saving

            # Success response
            response_data['message_code'] = 1000
            response_data['message_text'] = 'Success'
            response_data['message_data'] = {
                'publish_id': publish_id,
                'published_on': publish_data['PublishedOn'],
                'expiry_on': publish_data['ExpiryOn'],
                'deal_id': publish_data['Deal_id']
            }
        else:
            response_data['message_text'] = publish_serializer.errors
            debug.append('Publish data validation error.')

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)



from django.db.models import Max,F
# @api_view(['POST'])
# def filter_deals(request):
#     debug = []
#     response_data = {
#         'message_code': 999,
#         'message_text': 'Error occurred.',
#         'message_data': [],
#         'message_debug': debug
#     }

#     try:
#         # Retrieve filter parameters from the request body
#         company_name = request.data.get('companyname', None)
#         status_filter = request.data.get('status', None)  # 'active' or 'expired'
#         visible_options = request.data.get('visibleoptions', None)  # expected as '1,2,3' format

#         # Current timestamp for filtering active deals
#         current_timestamp = int(datetime.now().timestamp())

#         # Base query for non-deleted deals
#         deals_queryset = tblDeals.objects.filter(is_deleted=0)

#         # Filter by company name if provided
#         if company_name:
#             deals_queryset = deals_queryset.filter(CompanyName__icontains=company_name)

#         # Handle status filter
#         if status_filter == 'active':
#             deals_queryset = deals_queryset.filter(
#                 tblDealPublish_Deal_id__ExpiryOn__gte=current_timestamp,
#                 tblDealPublish_Deal_id__is_deleted=0
#             )
#         elif status_filter == 'expired':
#             deals_queryset = deals_queryset.filter(
#                 tblDealPublish_Deal_id__ExpiryOn__lt=current_timestamp,
#                 tblDealPublish_Deal_id__is_deleted=0
#             )

#         # Handle visibility options filter if provided
#         if visible_options:
#             visible_options_list = visible_options.split(',')
#             filters = Q()
#             if '1' in visible_options_list:
#                 filters |= Q(Show_to_Doctor=1)
#             if '2' in visible_options_list:
#                 filters |= Q(Show_to_Pharmacy=1)
#             if '3' in visible_options_list:
#                 filters |= Q(Show_to_Labs=1)
#             deals_queryset = deals_queryset.filter(filters)

#         # Prepare response data for each deal
#         deal_data_list = []
#         for deal in deals_queryset:
#             # Get the latest publish record for each deal
#             latest_publish = tblDealPublish.objects.filter(
#                 Deal_id=deal.Deal_id,
#                 is_deleted=0
#             ).order_by('-DealPublish_id').first()

#             if latest_publish:
#                 # Format dates and calculate remaining days
#                 publish_date = datetime.fromtimestamp(latest_publish.PublishedOn).strftime('%d-%m-%Y')
#                 expiry_date = datetime.fromtimestamp(latest_publish.ExpiryOn).strftime('%d-%m-%Y')
#                 remaining_days = (latest_publish.ExpiryOn - current_timestamp) // (24 * 60 * 60)
#                 status_message = 'active' if latest_publish.ExpiryOn >= current_timestamp else 'expired'

#                 # Serialize deal data
#                 deal_data = TblDealsSerializer(deal).data
#                 deal_data['PublishDate'] = publish_date
#                 deal_data['ExpiryDate'] = expiry_date
#                 deal_data['RemainingDays'] = remaining_days
#                 deal_data['Status'] = status_message

#                 deal_data_list.append(deal_data)

#         # Update response data for success
#         response_data['message_code'] = 1000
#         response_data['message_text'] = 'Deals fetched successfully'
#         response_data['message_data'] = deal_data_list

#     except Exception as e:
#         response_data['message_text'] = str(e)
#         debug.append(str(e))

#     return Response(response_data, status=status.HTTP_200_OK)
@api_view(['POST'])
def filter_deals(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    try:
        # Retrieve filter parameters from the request body
        company_name = request.data.get('companyname', None)
        status_filter = request.data.get('status', None)  # 'active' or 'expired'
        visible_options = request.data.get('visibleoptions', None)  # expected as '1,2,3' format

        # Current timestamp for filtering active deals
        current_timestamp = int(datetime.now().timestamp())

        # Base query for non-deleted deals
        deals_queryset = tblDeals.objects.filter(is_deleted=0)

        # Filter by company name if provided
        if company_name:
            deals_queryset = deals_queryset.filter(CompanyName__icontains=company_name)

        # Handle status filter based on latest publish details
        status_filter_conditions = Q()
        if status_filter == 'active':
            status_filter_conditions = Q(
                tblDealPublish_Deal_id__PublishedOn__lte=current_timestamp,
                tblDealPublish_Deal_id__ExpiryOn__gte=current_timestamp,
                tblDealPublish_Deal_id__is_deleted=0
            )
        elif status_filter == 'expired':
            status_filter_conditions = Q(
                tblDealPublish_Deal_id__ExpiryOn__lt=current_timestamp,
                tblDealPublish_Deal_id__is_deleted=0
            )
        elif status_filter == 'upcoming':
            status_filter_conditions = Q(
                tblDealPublish_Deal_id__PublishedOn__gt=current_timestamp,
                tblDealPublish_Deal_id__is_deleted=0
            )

        # Handle visibility options filter if provided
        if visible_options:
            visible_options_list = visible_options.split(',')
            visibility_conditions = Q()
            if '1' in visible_options_list:
                visibility_conditions |= Q(Show_to_Doctor=1)
            if '2' in visible_options_list:
                visibility_conditions |= Q(Show_to_Pharmacy=1)
            if '3' in visible_options_list:
                visibility_conditions |= Q(Show_to_Labs=1)
            deals_queryset = deals_queryset.filter(visibility_conditions)

        # Add filtering for the latest publish only
        deals_queryset = deals_queryset.annotate(
            latest_publish_id=Max('tblDealPublish_Deal_id__DealPublish_id')
        ).filter(
            Q(tblDealPublish_Deal_id__DealPublish_id=F('latest_publish_id')) & status_filter_conditions
        )

        # Prepare response data for each deal
        deal_data_list = []
        for deal in deals_queryset:
            latest_publish = tblDealPublish.objects.filter(
                Deal_id=deal.Deal_id,
                is_deleted=0
            ).order_by('-DealPublish_id').first()

            if latest_publish:
                # Format dates and calculate remaining days
                publish_date = datetime.fromtimestamp(latest_publish.PublishedOn).strftime('%d-%m-%Y')
                expiry_date = datetime.fromtimestamp(latest_publish.ExpiryOn).strftime('%d-%m-%Y')
                remaining_days = (latest_publish.ExpiryOn - current_timestamp) // (24 * 60 * 60)
                status_message = 'active' if latest_publish.ExpiryOn >= current_timestamp else 'expired'

                # Serialize deal data
                deal_data = TblDealsSerializer(deal).data
                deal_data['publish_id'] = latest_publish.DealPublish_id
                deal_data['PublishDate'] = publish_date
                deal_data['ExpiryDate'] = expiry_date
                deal_data['RemainingDays'] = remaining_days
                deal_data['Status'] = status_message

                deal_data_list.append(deal_data)

        # Update response data for success
        response_data['message_code'] = 1000
        response_data['message_text'] = 'Deals fetched successfully'
        response_data['message_data'] = deal_data_list

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)


# @api_view(['POST'])
# def get_active_deals_by_visible_to(request):
#     debug = []
#     response_data = {
#         'message_code': 999,
#         'message_text': 'Error occurred.',
#         'message_data': [],
#         'message_debug': debug
#     }

#     try:
#         # Retrieve filter parameter for visibility
#         visible_to = request.data.get('visible_to', None)  # expected as '1' for doctor, '2' for pharmacy, '3' for lab
#         if visible_to not in ['1', '2', '3']:
#             response_data['message_text'] = "Invalid visible_to parameter. Use '1' for doctor, '2' for pharmacy, or '3' for lab."
#             debug.append("Invalid visible_to parameter.")
#             return Response(response_data, status=status.HTTP_400_BAD_REQUEST)

#         # Current timestamp for filtering active deals
#         current_timestamp = int(datetime.now().timestamp())

#         # Filter for active deals based on the latest publish record for each deal
#         deals_queryset = tblDeals.objects.filter(is_deleted=0)

#         # Add visibility filter based on the provided parameter
#         if visible_to == '1':
#             deals_queryset = deals_queryset.filter(Show_to_Doctor=1)
#             visible_text = "doctor"
#         elif visible_to == '2':
#             deals_queryset = deals_queryset.filter(Show_to_Pharmacy=1)
#             visible_text = "pharmacy"
#         elif visible_to == '3':
#             deals_queryset = deals_queryset.filter(Show_to_Labs=1)
#             visible_text = "laboratory"

#         # Prepare response data for each deal with the latest publish record
#         deal_data_list = []
#         for deal in deals_queryset:
#             latest_publish = tblDealPublish.objects.filter(
#                 Deal_id=deal.Deal_id,
#                 is_deleted=0
#             ).order_by('-DealPublish_id').first()

#             if latest_publish and latest_publish.ExpiryOn >= current_timestamp:
#                 # Format dates and calculate remaining days
#                 publish_date = datetime.fromtimestamp(latest_publish.PublishedOn).strftime('%d-%m-%Y')
#                 expiry_date = datetime.fromtimestamp(latest_publish.ExpiryOn).strftime('%d-%m-%Y')
#                 remaining_days = (latest_publish.ExpiryOn - current_timestamp) // (24 * 60 * 60)

#                 # Serialize deal data
#                 deal_data = TblDealsSerializer(deal).data
#                 deal_data['PublishDate'] = publish_date
#                 deal_data['ExpiryDate'] = expiry_date
#                 deal_data['RemainingDays'] = remaining_days
#                 deal_data['Status'] = 'active'
#                 deal_data['DealPublish_id'] = latest_publish.DealPublish_id

#                 deal_data_list.append(deal_data)

#         # Check if there are any active deals found
#         if deal_data_list:
#             response_data['message_code'] = 1000
#             response_data['message_text'] = f'Active deals for {visible_text} fetched successfully'
#             response_data['message_data'] = deal_data_list
#         else:
#             response_data['message_code'] = 999
#             response_data['message_text'] = f'No active deals found for {visible_text}.'
#             response_data['message_data'] = []

#     except Exception as e:
#         response_data['message_text'] = str(e)
#         debug.append(str(e))

#     return Response(response_data, status=status.HTTP_200_OK)

# @api_view(['POST'])
# def get_active_deals_by_visible_to(request):
#     debug = []
#     response_data = {
#         'message_code': 999,
#         'message_text': 'Error occurred.',
#         'message_data': [],
#         'message_debug': debug
#     }

#     try:
#         # Retrieve filter parameters for visibility and optional user_id
#         visible_to = request.data.get('visible_to', None)  # expected as '1' for doctor, '2' for pharmacy, '3' for lab
#         user_id = request.data.get('user_id', None)  # Optional parameter

#         if visible_to not in ['1', '2', '3']:
#             response_data['message_text'] = "Invalid visible_to parameter. Use '1' for doctor, '2' for pharmacy, or '3' for lab."
#             debug.append("Invalid visible_to parameter.")
#             return Response(response_data, status=status.HTTP_400_BAD_REQUEST)

#         # Current timestamp for filtering active deals
#         current_timestamp = int(datetime.now().timestamp())

#         # Filter for active deals based on the latest publish record for each deal
#         deals_queryset = tblDeals.objects.filter(is_deleted=0)

#         # Add visibility filter based on the provided parameter
#         if visible_to == '1':
#             deals_queryset = deals_queryset.filter(Show_to_Doctor=1)
#             visible_text = "doctor"
#         elif visible_to == '2':
#             deals_queryset = deals_queryset.filter(Show_to_Pharmacy=1)
#             visible_text = "pharmacy"
#         elif visible_to == '3':
#             deals_queryset = deals_queryset.filter(Show_to_Labs=1)
#             visible_text = "laboratory"

#         # Prepare response data for each deal with the latest publish record
#         deal_data_list = []
#         for deal in deals_queryset:
#             latest_publish = tblDealPublish.objects.filter(
#                 Deal_id=deal.Deal_id,
#                 is_deleted=0
#             ).order_by('-DealPublish_id').first()

#             if latest_publish and latest_publish.ExpiryOn >= current_timestamp:
#                 # Format dates and calculate remaining days
#                 publish_date = datetime.fromtimestamp(latest_publish.PublishedOn).strftime('%d-%m-%Y')
#                 expiry_date = datetime.fromtimestamp(latest_publish.ExpiryOn).strftime('%d-%m-%Y')
#                 remaining_days = (latest_publish.ExpiryOn - current_timestamp) // (24 * 60 * 60)

#                 # Serialize deal data
#                 deal_data = TblDealsSerializer(deal).data
#                 deal_data['PublishDate'] = publish_date
#                 deal_data['ExpiryDate'] = expiry_date
#                 deal_data['RemainingDays'] = remaining_days
#                 deal_data['Status'] = 'active'
#                 deal_data['DealPublish_id'] = latest_publish.DealPublish_id

#                 # Check if user_id is provided and add deal action details if available
#                 if user_id:
#                     deal_action_record = tblDealActionRecorder.objects.filter(
#                         DealPublish_id=latest_publish.DealPublish_id,
#                         DealActionUser_id=user_id,
#                         DealActionUser_type=int(visible_to),
#                         is_deleted=0
#                     ).first()
                    
#                     if deal_action_record:
#                         deal_data['dealactionrecorder'] = {
#                             'DealAction_id': deal_action_record.DealAction_id,
#                             'DealActionType': deal_action_record.DealActionType,
#                             'DealActionUser_id': deal_action_record.DealActionUser_id,
#                             'DealActionUser_type': deal_action_record.DealActionUser_type,
#                         }

#                 deal_data_list.append(deal_data)

#         # Check if there are any active deals found
#         if deal_data_list:
#             response_data['message_code'] = 1000
#             response_data['message_text'] = f'Active deals for {visible_text} fetched successfully'
#             response_data['message_data'] = deal_data_list
#         else:
#             response_data['message_code'] = 999
#             response_data['message_text'] = f'No active deals found for {visible_text}.'
#             response_data['message_data'] = []

#     except Exception as e:
#         response_data['message_text'] = str(e)
#         debug.append(str(e))

#     return Response(response_data, status=status.HTTP_200_OK)

@api_view(['POST'])
def get_active_deals_by_visible_to(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    try:
        # Retrieve filter parameters for visibility and optional user_id
        visible_to = request.data.get('visible_to', None)  # expected as '1' for doctor, '2' for pharmacy, '3' for lab
        user_id = request.data.get('user_id', None)  # Optional parameter

        if visible_to not in ['1', '2', '3']:
            response_data['message_text'] = "Invalid visible_to parameter. Use '1' for doctor, '2' for pharmacy, or '3' for lab."
            debug.append("Invalid visible_to parameter.")
            return Response(response_data, status=status.HTTP_400_BAD_REQUEST)

        # Current timestamp for filtering active deals
        current_timestamp = int(datetime.now().timestamp())

        # Filter for active deals based on the latest publish record for each deal
        deals_queryset = tblDeals.objects.filter(is_deleted=0)

        # Add visibility filter based on the provided parameter
        if visible_to == '1':
            deals_queryset = deals_queryset.filter(Show_to_Doctor=1)
            visible_text = "doctor"
        elif visible_to == '2':
            deals_queryset = deals_queryset.filter(Show_to_Pharmacy=1)
            visible_text = "pharmacy"
        elif visible_to == '3':
            deals_queryset = deals_queryset.filter(Show_to_Labs=1)
            visible_text = "laboratory"

        # Prepare response data for each deal with the latest publish record
        deal_data_list = []
        for deal in deals_queryset:
            latest_publish = tblDealPublish.objects.filter(
                Deal_id=deal.Deal_id,
                is_deleted=0
            ).order_by('-DealPublish_id').first()

            if latest_publish and (latest_publish.PublishedOn <= current_timestamp <= latest_publish.ExpiryOn):
                # Format dates and calculate remaining days
                publish_date = datetime.fromtimestamp(latest_publish.PublishedOn).strftime('%d-%m-%Y')
                expiry_date = datetime.fromtimestamp(latest_publish.ExpiryOn).strftime('%d-%m-%Y')
                remaining_days = (latest_publish.ExpiryOn - current_timestamp) // (24 * 60 * 60)

                # Serialize deal data
                deal_data = TblDealsSerializer(deal).data
                deal_data['PublishDate'] = publish_date
                deal_data['ExpiryDate'] = expiry_date
                deal_data['RemainingDays'] = remaining_days
                deal_data['Status'] = 'active'
                deal_data['DealPublish_id'] = latest_publish.DealPublish_id

                # Check if user_id is provided and add deal action details if available
                if user_id:
                    deal_action_record = tblDealActionRecorder.objects.filter(
                        DealPublish_id=latest_publish.DealPublish_id,
                        DealActionUser_id=user_id,
                        DealActionUser_type=visible_to,
                        is_deleted=0
                    ).first()

                    if deal_action_record:
                        # Add existing deal action record details
                        deal_data['dealactionrecorder'] = {
                            'DealAction_id': deal_action_record.DealAction_id,
                            'DealActionType': deal_action_record.DealActionType,
                            'DealLike': deal_action_record.DealLike,
                            'DealInterest': deal_action_record.DealInterest,
                            'DealShare': deal_action_record.DealShare,
                            'DealActionUser_id': deal_action_record.DealActionUser_id,
                            'DealActionUser_type': deal_action_record.DealActionUser_type,
                        }
                    else:
                        # Create new deal action record if none exists
                        new_deal_action = tblDealActionRecorder.objects.create(
                            DealPublish_id=latest_publish,
                            DealActionUser_id=user_id,
                            DealActionUser_type=int(visible_to),
                            DealActionType=0,
                            created_on=int(datetime.now().timestamp()),
                            DealActionDateTime= int(datetime.now().timestamp())
                        )

                        # Increment DealViews in tblDeals if a new record is created
                        deal.DealViews += 1
                        deal.save()

                        # Add new record details to response
                        deal_data['dealactionrecorder'] = {
                            'DealAction_id': new_deal_action.DealAction_id,
                            'DealActionType': new_deal_action.DealActionType,
                            'DealLike': new_deal_action.DealLike,
                            'DealInterest': new_deal_action.DealInterest,
                            'DealShare': new_deal_action.DealShare,
                            'DealActionUser_id': new_deal_action.DealActionUser_id,
                            'DealActionUser_type': new_deal_action.DealActionUser_type,
                        }

                deal_data_list.append(deal_data)

        # Check if there are any active deals found
        if deal_data_list:
            response_data['message_code'] = 1000
            response_data['message_text'] = f'Active deals for {visible_text} fetched successfully'
            response_data['message_data'] = deal_data_list
        else:
            response_data['message_code'] = 999
            response_data['message_text'] = f'No active deals found for {visible_text}.'
            response_data['message_data'] = []

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)


@api_view(['POST'])
def insert_deal_action(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    try:
        # Retrieve mandatory fields from request
        deal_publish_id = request.data.get('DealPublish_id')
        deal_action_user_id = request.data.get('DealActionUser_id')
        deal_action_user_type = request.data.get('DealActionUser_type')

        # Validate required parameters
        if not deal_publish_id or not deal_action_user_id or deal_action_user_type not in [1, 2, 3]:
            response_data['message_text'] = 'Missing or invalid required parameters.'
            debug.append('DealPublish_id, DealActionUser_id, and valid DealActionUser_type are required.')
            return Response(response_data, status=status.HTTP_200_OK)

        # Check if the provided DealPublish_id exists
        try:
            tblDealPublish.objects.get(DealPublish_id=deal_publish_id, is_deleted=0)
        except tblDealPublish.DoesNotExist:
            response_data['message_text'] = 'Invalid DealPublish_id. Deal not found.'
            debug.append('DealPublish_id does not exist or is deleted.')
            return Response(response_data, status=status.HTTP_200_OK)

        # Check if a record with the same combination of DealPublish_id, DealActionUser_id, and DealActionUser_type already exists
        existing_record = tblDealActionRecorder.objects.filter(
            DealPublish_id=deal_publish_id,
            DealActionUser_id=deal_action_user_id,
            DealActionUser_type=deal_action_user_type,
            is_deleted=0
        ).first()

        if existing_record:
            response_data['message_text'] = 'Deal action already added for this user and publish combination.'
            response_data['message_code'] = 1001
            return Response(response_data, status=status.HTTP_200_OK)

        # Create the new action record
        action_data = {
            'DealActionType': request.data.get('DealActionType', 0),  # Default to 0 (View) if not specified
            'DealActionDateTime': int(datetime.now().timestamp()),
            'DealPublish_id': deal_publish_id,
            'DealActionUser_id': deal_action_user_id,
            'DealActionUser_type': deal_action_user_type,
            'created_on': int(datetime.now().timestamp()),
            'created_by': request.data.get('created_by', deal_action_user_id),  # Optional created_by, defaults to user
        }

        # Serialize and save the action data
        action_serializer = TblDealActionRecorderSerializer(data=action_data)
        if action_serializer.is_valid():
            action_serializer.save()
            response_data['message_code'] = 1000
            response_data['message_text'] = 'Deal action recorded successfully.'
            response_data['message_data'] = action_serializer.data
        else:
            response_data['message_text'] = 'Invalid data for recording action.'
            debug.extend(action_serializer.errors)

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)

# @api_view(['POST'])
# def update_deal_action_type_by_DealactionId(request):
#     response_data = {
#         'message_code': 999,
#         'message_text': 'Error occurred.',
#         'message_data': [],
#     }
#     try:
#         # Retrieve parameters from request data
#         dealaction_id = request.data.get('dealaction_id')
#         deal_id = request.data.get('deal_id')
#         dealactiontype = request.data.get('dealactiontype')

#         # Validate parameters
#         if not dealaction_id or not dealactiontype or not deal_id:
#             response_data['message_text'] = " 'dealaction_id','Deal_id' ,dealactiontype' are required."
#             return Response(response_data, status=status.HTTP_200_OK)

#         # Fetch the record by dealaction_id
#         deal_action_record = tblDealActionRecorder.objects.filter(
#             DealAction_id=dealaction_id,
#             is_deleted=0
#         ).first()

#         # Fetch the record by deal_id
#         deal = tblDeals.objects.filter(
#             Dealid=deal_id,
#             is_deleted=0
#         ).first()

#         # Check if record exists
#         if not deal_action_record:
#             response_data['message_text'] = "No record found for the provided dealaction_id."
#             return Response(response_data, status=status.HTTP_200_OK)

#         # Determine DealActionType and update DealLike or DealInterest based on dealactiontype string
#         if dealactiontype.lower() == 'like':
#             deal_action_record.DealLike = 1
#             deal.DealLikes += 1
#         elif dealactiontype.lower() == 'unlike':
#             deal_action_record.DealLike = 0
#             deal.DealLikes -= 1
#         elif dealactiontype.lower() == 'interest':
#             deal_action_record.DealInterest = 1
#             deal.DealInterests += 1
#         elif dealactiontype.lower() == 'uninterest':
#             deal_action_record.DealInterest = 0
#             deal.DealInterests-=1
#         else:
#             response_data['message_text'] = "Invalid 'dealactiontype' value. Use 'like', 'unlike', 'interest', or 'uninterest'."
#             return Response(response_data, status=status.HTTP_200_OK)

#         # Save the changes
#         deal_action_record.save()
#         deal.save()

#         # Prepare success response
#         response_data['message_code'] = 1000
#         response_data['message_text'] = f"Deal action type updated successfully to '{dealactiontype}'."
#         response_data['message_data'] = {
#             'DealAction_id': deal_action_record.DealAction_id,
#             'DealLike': deal_action_record.DealLike,
#             'DealInterest': deal_action_record.DealInterest,
#         }

#     except Exception as e:
#         response_data['message_text'] = str(e)

#     return Response(response_data, status=status.HTTP_200_OK)
from django.db import transaction
@api_view(['POST'])
def update_deal_action_type_by_DealactionId(request):
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
    }
    try:
        # Retrieve parameters from request data
        dealaction_id = request.data.get('dealaction_id')
        deal_id = request.data.get('deal_id')
        dealactiontype = request.data.get('dealactiontype')

        # Validate parameters
        if not dealaction_id or not dealactiontype or not deal_id:
            response_data['message_text'] = " 'dealaction_id', 'deal_id', and 'dealactiontype' are required."
            return Response(response_data, status=status.HTTP_200_OK)

        # Fetch the records by dealaction_id and deal_id
        deal_action_record = tblDealActionRecorder.objects.filter(
            DealAction_id=dealaction_id,
            is_deleted=0
        ).first()
        deal = tblDeals.objects.filter(
            Deal_id=deal_id,
            is_deleted=0
        ).first()

        # Check if records exist
        if not deal_action_record:
            response_data['message_text'] = "No record found for the provided dealaction_id."
            return Response(response_data, status=status.HTTP_200_OK)
        if not deal:
            response_data['message_text'] = "No record found for the provided deal_id."
            return Response(response_data, status=status.HTTP_200_OK)

        # Update values based on dealactiontype
        with transaction.atomic():
            if dealactiontype.lower() == 'like':
                deal_action_record.DealLike = 1
                deal.DealLikes = max(deal.DealLikes + 1, 0)  # Ensure non-negative count
            elif dealactiontype.lower() == 'unlike':
                deal_action_record.DealLike = 0
                deal.DealLikes = max(deal.DealLikes - 1, 0)
            elif dealactiontype.lower() == 'interest':
                deal_action_record.DealInterest = 1
                deal.DealInterests = max(deal.DealInterests + 1, 0)
            elif dealactiontype.lower() == 'uninterest':
                deal_action_record.DealInterest = 0
                deal.DealInterests = max(deal.DealInterests - 1, 0)
            else:
                response_data['message_text'] = "Invalid 'dealactiontype' value. Use 'like', 'unlike', 'interest', or 'uninterest'."
                return Response(response_data, status=status.HTTP_200_OK)

            # Save changes
            deal_action_record.save()
            deal.save()

        # Prepare success response
        response_data['message_code'] = 1000
        response_data['message_text'] = f"Deal action type updated successfully to '{dealactiontype}'."
        response_data['message_data'] = {
            'DealAction_id': deal_action_record.DealAction_id,
            'DealLike': deal_action_record.DealLike,
            'DealInterest': deal_action_record.DealInterest,
            'Total DealLikes': deal.DealLikes,
            'Total DealInterests': deal.DealInterests,
        }

    except Exception as e:
        response_data['message_text'] = str(e)

    return Response(response_data, status=status.HTTP_200_OK)


########################api for Death Certificate
@api_view(['POST'])
def insert_death_certificate_details(request):
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred while inserting death certificate.',
        'message_data': [],
    }
    try:
        # Extract and validate request data
        patient_name = request.data.get('patient_name')
        patient_age = request.data.get('patient_age')
        patient_gender = request.data.get('patient_gender')
        issue_date = request.data.get('issue_date')
        death_date = request.data.get('death_date')

        # Check required fields
        if not patient_name or not patient_age or not patient_gender or not issue_date or not death_date:
            response_data['message_text'] = "Missing required fields: 'patient_name', 'patient_age', 'patient_gender', 'issue_date', 'death_date'."
            return Response(response_data, status=status.HTTP_200_OK)

        # Serialize and save the data
        with transaction.atomic():
            serializer = TblDeathCertificateSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                response_data['message_code'] = 1000
                response_data['message_text'] = 'Death certificate inserted successfully.'
                response_data['message_data'] = serializer.data
            else:
                response_data['message_text'] = serializer.errors
                return Response(response_data, status=status.HTTP_200_OK)

    except Exception as e:
        response_data['message_text'] = str(e)

    return Response(response_data, status=status.HTTP_200_OK)

@api_view(['POST'])
def update_death_certificate_details(request):
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred while updating death certificate.',
        'message_data': [],
    }
    try:
        # Extract death_certificate_id from request
        death_certificate_id = request.data.get('death_certificate_id')
        if not death_certificate_id:
            response_data['message_text'] = "The 'death_certificate_id' field is required."
            return Response(response_data, status=status.HTTP_200_OK)

        # Fetch the death certificate record
        death_certificate = tblDeathCertificate.objects.filter(
            death_certificate_id=death_certificate_id, 
            IsDeleted=0
        ).first()

        if not death_certificate:
            response_data['message_text'] = f"No death certificate found with ID {death_certificate_id}."
            return Response(response_data, status=status.HTTP_200_OK)

        # Update the record within a transaction
        with transaction.atomic():
            serializer = TblDeathCertificateSerializer(death_certificate, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                response_data['message_code'] = 1000
                response_data['message_text'] = 'Death certificate updated successfully.'
                response_data['message_data'] = serializer.data
            else:
                response_data['message_text'] = serializer.errors
                return Response(response_data, status=status.HTTP_200_OK)

    except Exception as e:
        response_data['message_text'] = str(e)

    return Response(response_data, status=status.HTTP_200_OK)



from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_RIGHT
from django.conf import settings
import os
from pytz import timezone
from rest_framework.response import Response
from rest_framework.decorators import api_view

@api_view(['POST'])
def generate_death_certificate_pdf(request):
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred while generating PDF.',
        'pdf_path': None,
    }
    try:
        death_certificate_id = request.data.get('death_certificate_id')
        if not death_certificate_id:
            response_data['message_text'] = "The 'death_certificate_id' is required."
            return Response(response_data, status=200)

        # Fetch death certificate record
        death_certificate = tblDeathCertificate.objects.filter(
            death_certificate_id=death_certificate_id, IsDeleted=0
        ).first()

        if not death_certificate:
            response_data['message_text'] = "Death certificate not found."
            return Response(response_data, status=200)

        # Convert death date to local time with AM/PM
        death_date = death_certificate.death_date
        if death_date:
            local_tz = timezone("Asia/Kolkata")  # Adjust timezone as needed
            local_death_date = death_date.astimezone(local_tz)
            formatted_death_time = local_death_date.strftime("%I:%M:%S %p")
        else:
            formatted_death_time = "N/A"

        # Output Path
        output_dir = os.path.join(settings.BASE_DIR, 'staticfiles/death_certificates')
        os.makedirs(output_dir, exist_ok=True)
        pdf_filename = f"{death_certificate_id}.pdf"
        pdf_path = os.path.join(output_dir, pdf_filename)

        # Setup PDF
        doc = SimpleDocTemplate(pdf_path, pagesize=A4, leftMargin=50, rightMargin=50, topMargin=50, bottomMargin=50)
        elements = []
        styles = getSampleStyleSheet()

        # Styles for alignment
        center_aligned_style = ParagraphStyle(
            "CenterAligned",
            parent=styles["Normal"],
            alignment=TA_CENTER,
        )

        right_aligned_style = ParagraphStyle(
            "RightAligned",
            parent=styles["Normal"],
            alignment=TA_RIGHT,
            fontSize=8,  # Decrease font size for right-aligned content
        )

        last_right_aligned_style = ParagraphStyle(
            "RightAligned",
            parent=styles["Normal"],
            alignment=TA_RIGHT,
            fontSize=11,  # Decrease font size for right-aligned content
        )

        # Title Section
        title_style = ParagraphStyle(
            "Title",
            fontName="Helvetica-Bold",
            fontSize=12,
            alignment=TA_CENTER,
        )
        elements.append(Paragraph("FORM NO. 4A", title_style))
        elements.append(Paragraph("(See Rule 7)", center_aligned_style))
        elements.append(Paragraph("MEDICAL CERTIFICATE OF CAUSE OF DEATH", title_style))
        elements.append(Paragraph("(For non-institutional deaths. Not to be used for still births)", center_aligned_style))
        elements.append(Paragraph("To be sent to Registrar along with Form No. 2 (Death Report)", center_aligned_style))
        elements.append(Spacer(1, 20))

        # Certification Section
        certification_text = (
            f"I hereby certify that the deceased Shri/Smt/Km <b>{death_certificate.patient_name or 'N/A'}</b>, "
            f"<b>{death_certificate.relation_with_patient or 'N/A'}</b> of <b>{death_certificate.relative_name or 'N/A'}</b>, "
            f"resident of <b>{death_certificate.address or 'N/A'}</b>, was under my treatment from "
            f"<b>{death_certificate.treatment_Starton.strftime('%d-%m-%Y') if death_certificate.treatment_Starton else 'N/A'}</b> to <b>{death_certificate.treatment_Endon.strftime('%d-%m-%Y') if death_certificate.treatment_Endon else 'N/A'}</b> "
            f"and he/she died on <b>{local_death_date.strftime('%d-%m-%Y')}</b> at <b>{formatted_death_time}</b>."
        )
        elements.append(Paragraph(certification_text, styles["Normal"]))
        elements.append(Spacer(1, 20))

        # Table Section
        gender = "Male" if death_certificate.patient_gender == 0 else "Female" if death_certificate.patient_gender == 1 else "N/A"
        table_data = [
            [
                Paragraph(f"<b>Name:</b> {death_certificate.patient_name or 'N/A'}<br/>"
                    f"<b>Age:</b> {death_certificate.patient_age or 'N/A'}<br/>"
                    f"<b>Gender:</b> {gender}<br/>", styles["Normal"]),
                Paragraph("<b>INTERVAL BETWEEN ONSET AND DEATH</b>", styles["Normal"]),
                Paragraph("<b>FOR USE OF STATISTICAL OFFICE</b>", styles["Normal"]),
            ],
            [
                Paragraph(
                    f"<b>Cause of Death :</b><br/><br/>"
                    f"<b>Immediate cause:</b> {death_certificate.immediate_cause or 'N/A'}<br/>"
                    f"<b>Antecedent cause:</b> {death_certificate.antendent_cause or 'N/A'}<br/>"
                    f"<b>Other conditions:</b> {death_certificate.condition_cause or 'N/A'}",
                    styles["Normal"],
                ),
                Paragraph(f"<b>{death_certificate.onset_to_death_interval or 'N/A'}</b>", styles["Normal"]),
                " ",
            ],
        ]
        table_style = TableStyle([
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
        ])
        col_widths = [250, 100, 100]
        table = Table(table_data, colWidths=col_widths)
        table.setStyle(table_style)
        elements.append(table)
        elements.append(Spacer(1, 20))

        # Female-Specific Section
        pregnancy_related = "Yes" if death_certificate.pregnancy_related_death == 1 else "No"
        delivery_status = "Yes" if death_certificate.delivery_status == 1 else "No"
        elements.append(Paragraph(f"If deceased was a female, was pregnancy the death associated with? <b>{pregnancy_related}</b>", styles["Normal"]))
        elements.append(Paragraph(f"If yes, was there a delivery? <b>{delivery_status}</b>", styles["Normal"]))
        elements.append(Spacer(1, 10))

        # Add Black Line and Practitioner Details
        elements.append(Paragraph("-------------------------------------------------------------------------------------------------------------------------------------------------"))  # Ensuring black line visibility
        elements.append(Paragraph("Name and signature of the Medical Practitioner certifying the cause of death", right_aligned_style))
        elements.append(Paragraph("Date of verification ………………………………………………………………….", right_aligned_style))
        elements.append(Spacer(1, 10))
        elements.append(Paragraph("-------------------------------------------------------------------------------------------------------------------------------------------------"))  # Black line below the practitioner details

        # Footer Section
        elements.append(Paragraph("<b>SEE REVERSE FOR INSTRUCTIONS</b>", center_aligned_style))
        elements.append(Paragraph("-------------------------------------------------------------------------------------------------------------------------------------------------"))  # Black line after footer title

        # Full "Certified that" Section with dynamic data
        footer_text = (
            f"Certified that Shri/Smt/Kum <b>{death_certificate.patient_name or 'N/A'}</b>, "
            f"<b>{death_certificate.relation_with_patient or 'N/A'}</b> of Shri/Smt/Kum <b>{death_certificate.relative_name or 'N/A'}</b>,<br/>"
            f"R/O <b>{death_certificate.address or 'N/A'}</b> was under my treatment from "
            f"<b>{death_certificate.treatment_Starton.strftime('%d-%m-%Y') if death_certificate.treatment_Starton else 'N/A'}</b> to <b>{death_certificate.treatment_Endon.strftime('%d-%m-%Y') if death_certificate.treatment_Endon else 'N/A'}</b>.<br/>"
            f"He/she expired on <b>{local_death_date.strftime('%d-%m-%Y')}</b> at <b>{formatted_death_time}</b>."
        )
        elements.append(Paragraph(footer_text, last_right_aligned_style))
        elements.append(Spacer(1, 20))

        # Doctor Signature Block (with dynamically filled name)
        doctor_signature = (
            f"Doctor: <b>{death_certificate.Doctor_name or 'N/A'}</b><br/>"
            f"Signature and address of Medical Practitioner/<br/>"
            f"Medical attendant with Registration No."
        )
        elements.append(Paragraph(doctor_signature, right_aligned_style))
        elements.append(Spacer(1, 20))

        # Build PDF
        doc.build(elements)

        response_data.update({
            'message_code': 1000,
            'message_text': "PDF generated successfully.",
            'pdf_path': f"/staticfiles/death_certificates/{pdf_filename}",
        })

    except Exception as e:
        response_data['message_text'] = str(e)

    return Response(response_data, status=200)



############################Medical Certificate
@api_view(['GET'])
def get_all_certificate_masters(request):
    try:
        # Fetch all certificate master records
        certificate_masters = tblCertificateMaster.objects.filter(IsDeleted=0)  # Exclude deleted records
        serializer = TblCertificateMasterSerializer(certificate_masters, many=True)
        
        # Return response with serialized data
        return Response({
            'message_code': 1000,
            'message_text': 'Fetched all certificate masters successfully.',
            'message_data': serializer.data
        })

    except Exception as e:
        return Response({
            'message_code': 999,
            'message_text': f'Error: {str(e)}',
            'message_data': []
        })


@api_view(['POST'])
def insert_certificate_issue(request):
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred while inserting certificate issue.',
        'message_data': [],
    }
    try:
        # Serialize and save the data
        with transaction.atomic():
            serializer = TblCertificateIssueSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                response_data['message_code'] = 1000
                response_data['message_text'] = 'Certificate issued successfully.'
                response_data['message_data'] = serializer.data
            else:
                response_data['message_text'] = serializer.errors
                return Response(response_data, status=status.HTTP_400_BAD_REQUEST)

    except Exception as e:
        response_data['message_text'] = str(e)

    return Response(response_data, status=status.HTTP_200_OK)

@api_view(['POST'])
def update_certificate_issue(request):
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred while updating the certificate details.',
        'message_data': [],
    }
    try:
        # Extract the CertificateIssue_id from the request
        certificate_id = request.data.get('CertificateIssue_id')

        # Validate the CertificateIssue_id
        if not certificate_id:
            response_data['message_text'] = "'CertificateIssue_id' is required."
            return Response(response_data, status=status.HTTP_400_BAD_REQUEST)

        # Fetch the certificate issue record
        certificate_issue = tblCertificateIssue.objects.filter(CertificateIssue_id=certificate_id).first()

        if not certificate_issue:
            response_data['message_text'] = "No record found for the provided 'CertificateIssue_id'."
            return Response(response_data, status=status.HTTP_404_NOT_FOUND)

        # Update the certificate details using the serializer
        serializer = TblCertificateIssueSerializer(instance=certificate_issue, data=request.data, partial=True)

        if serializer.is_valid():
            with transaction.atomic():
                serializer.save()
            response_data['message_code'] = 1000
            response_data['message_text'] = 'Certificate details updated successfully.'
            response_data['message_data'] = serializer.data
        else:
            response_data['message_text'] = serializer.errors
            return Response(response_data, status=status.HTTP_400_BAD_REQUEST)

    except Exception as e:
        response_data['message_text'] = str(e)

    return Response(response_data, status=status.HTTP_200_OK)



######################api to genarate pdf############################

def create_pdf_header(header_data, styles):
    """Generate header content based on settings."""
    table_data = []
    if header_data:
        options = ['doctor_name','clinic_name', 'clinic_address','Regno']
        for option in options:
            if header_data.get(option):
                table_data.append([Paragraph(header_data[option], styles['Normal'])])
    else:
        table_data.append([Paragraph("Default Header", styles['Normal'])])

    return Table(table_data, style=TableStyle([('ALIGN', (0, 0), (-1, -1), 'CENTER')]))

@api_view(['POST'])
def generate_certificate_issue_pdf(request):
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred while generating PDF.',
        'pdf_path': None,
    }
    try:
        certificate_id = request.data.get('CertificateIssue_id')
        if not certificate_id:
            response_data['message_text'] = "The 'CertificateIssue_id' is required."
            return Response(response_data, status=200)

        # Fetch certificate record
        certificate = tblCertificateIssue.objects.filter(CertificateIssue_id=certificate_id, IsDeleted=0).first()

        if not certificate:
            response_data['message_text'] = "Certificate not found."
            return Response(response_data, status=200)

        # Prepare output path
        output_dir = os.path.join(settings.BASE_DIR, 'staticfiles/MedicalCertificates')
        os.makedirs(output_dir, exist_ok=True)
        pdf_filename = f"certificate_{certificate_id}.pdf"
        pdf_path = os.path.join(output_dir, pdf_filename)

        # Setup PDF
        doc = SimpleDocTemplate(pdf_path, pagesize=A4, leftMargin=50, rightMargin=50, topMargin=20, bottomMargin=50)
        elements = []
        styles = getSampleStyleSheet()

        # Add Title Based on Certificate Type
        title = ""
        if certificate.IssueCertificate_Type == 1:
            title = "FITNESS CERTIFICATE"
        elif certificate.IssueCertificate_Type == 2:
            title = "UNFIT CERTIFICATE"
        if title:
            title_style = ParagraphStyle(
                'Title',
                parent=styles['Heading1'],
                alignment=1,  # Center-aligned
                fontSize=14,
                spaceAfter=20,
                leading=18
            )
            elements.append(Paragraph(f"<b>{title}</b>", title_style))

        # Header Section
        header_data = {'doctor_name':"Dr. "+certificate.doctor_id.doctor_firstname+" "+certificate.doctor_id.doctor_lastname,'clinic_name':certificate.location_id.location_title,'clinic_address':certificate.location_id.location_address,'Regno':f"Regd.No.: {certificate.doctor_id.doctor_registrationno}"}  # Add logic to fetch prescription settings if required
        header = create_pdf_header(header_data, styles)
        elements.append(header)
         # Add Black Horizontal Line
        # elements.append(Spacer(1, 5))
        elements.append(Table([['']], colWidths=[500], style=TableStyle([
            ('LINEBELOW', (0, 0), (-1, 0), 1, colors.black),
        ])))
        elements.append(Spacer(1, 20))

        # Add Signature Placeholder
        elements.append(Paragraph("Signature of the Govt. servant ……………………………………………………………..", styles['Normal']))
        elements.append(Spacer(1, 20))

        # Add Certificate Body
        certificate_body = certificate.IssueCertificate_body or ""
        elements.append(Paragraph(certificate_body, styles['Normal']))
        elements.append(Spacer(1, 20))

        # Add Footer Details
        formatted_Issuedate = certificate.issue_date.strftime("%d-%m-%Y") if certificate.issue_date else "N/A"
        elements.append(Paragraph(f"Date: {formatted_Issuedate}", ParagraphStyle('Left', alignment=0)))  # Left-aligned
        elements.append(Spacer(1, 10))
        footer_text = "Authorized Medical Attendant<br/>…………………………… Hospital/Dispensary<br/>or other Registered Medical Practitioner"
        elements.append(Paragraph(footer_text, ParagraphStyle('Right', alignment=2)))  # Right-aligned

        # Build PDF
        doc.build(elements)

        response_data.update({
            'message_code': 1000,
            'message_text': "PDF generated successfully.",
            'pdf_path': f"/staticfiles/MedicalCertificates/{pdf_filename}",
        })

    except Exception as e:
        response_data['message_text'] = str(e)

    return Response(response_data, status=200)


@api_view(['POST'])
def get_certificate_issue_details_by_patientid(request):
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred while fetching certificate details.',
        'message_data': [],
    }

    try:
        # Extract the patient_id from the request
        patient_id = request.data.get('patient_id')

        # Validate the patient_id
        if not patient_id:
            response_data['message_text'] = "'patient_id' is required."
            return Response(response_data, status=status.HTTP_200_OK)

        # Fetch certificate issue records for the given patient_id
        certificates = tblCertificateIssue.objects.filter(patient_id=patient_id, IsDeleted=0).order_by('-CreatedOn')

        if not certificates.exists():
            response_data['message_text'] = "No records found for the provided 'patient_id'."
            return Response(response_data, status=status.HTTP_200_OK)

        certificate_list = []

        for cert in certificates:
            # Determine certificate type within the API logic
            cert_type = "Fitness Certificate" if cert.IssueCertificate_Type == 1 else "Unfit Certificate" if cert.IssueCertificate_Type == 2 else "Unknown"

            # Get doctor name
            doctor_name = f"{cert.doctor_id.doctor_firstname} {cert.doctor_id.doctor_lastname}" if cert.doctor_id else "Unknown"

            # Generate PDF URL dynamically
            pdf_url = f"https://drishtis.app/bringmycaremaster/static/MedicalCertificates/certificate_{cert.CertificateIssue_id}.pdf"

            certificate_list.append({
                'CertificateIssue_id': cert.CertificateIssue_id,
                'issue_date': cert.issue_date.strftime('%d-%m-%Y') if cert.issue_date else None,
                'IssueCertificate_Type': cert_type,
                'Doctor_name': doctor_name,
                'pdf_url': pdf_url,  # Added PDF URL
            })

        response_data['message_code'] = 1000
        response_data['message_text'] = 'Certificate details fetched successfully.'
        response_data['message_data'] = certificate_list

    except Exception as e:
        response_data['message_text'] = str(e)

    return Response(response_data, status=status.HTTP_200_OK)



###################API for MedicineRemainder
@api_view(["POST"])
def insert_medicine_reminder(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    try:
        # Extract required fields from request
        consultation_id = request.data.get('consultation_id')
        patient_medication_id = request.data.get('patient_medication_id')
        patient_id = request.data.get('patient_id')
        medicine_name = request.data.get('medicine_name')
        reminders = request.data.get('reminders', [])

        # Validate required fields
        if not consultation_id:
            response_data['message_text'] = 'Consultation ID is required.'
            return Response(response_data, status=status.HTTP_200_OK)

        if not patient_medication_id:
            response_data['message_text'] = 'Patient Medication ID is required.'
            return Response(response_data, status=status.HTTP_200_OK)

        if not patient_id:
            response_data['message_text'] = 'Patient ID is required.'
            return Response(response_data, status=status.HTTP_200_OK)

        if not medicine_name:
            response_data['message_text'] = 'Medicine name is required.'
            return Response(response_data, status=status.HTTP_200_OK)

        if not reminders:
            response_data['message_text'] = 'Reminders list is required.'
            return Response(response_data, status=status.HTTP_200_OK)

        created_reminders = []

        # Insert each reminder
        for reminder in reminders:
            try:
                # Parse date correctly
                date = datetime.strptime(reminder['date'], "%d-%m-%Y").date()

                # Parse time fields (handle empty values)
                morning = datetime.strptime(reminder['morning'], "%H:%M").time() if reminder['morning'] else None
                afternoon = datetime.strptime(reminder['afternoon'], "%H:%M").time() if reminder['afternoon'] else None
                night = datetime.strptime(reminder['night'], "%H:%M").time() if reminder['night'] else None

                # Insert into database
                reminder_instance = MedicineReminder.objects.create(
                    consultation_id=consultation_id,
                    patient_medication_id=patient_medication_id,
                    patient_id=patient_id,
                    medicine_name=medicine_name,
                    date=date,
                    morning=morning,
                    afternoon=afternoon,
                    night=night,
                )

                created_reminders.append(MedicineReminderSerializer(reminder_instance).data)

            except Exception as e:
                debug.append(f"Error inserting reminder for date {reminder['date']}: {str(e)}")

        # Success response
        response_data['message_code'] = 1000
        response_data['message_text'] = 'Medicine reminders saved successfully.'
        response_data['message_data'] = created_reminders

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)

@api_view(["POST"])
def get_medicine_reminder(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    try:
        # Extract query parameters
        consultation_id = request.data.get('consultation_id')
        patient_medication_id = request.data.get('patient_medication_id')
        patient_id = request.data.get('patient_id')
        medicineremainder_id = request.data.get('medicineremainder_id')

        # Querying the database
        filters = {'is_deleted': 0}
        if consultation_id:
            filters['consultation_id'] = consultation_id
        if patient_medication_id:
            filters['patient_medication_id'] = patient_medication_id
        if patient_id:
            filters['patient_id'] = patient_id
        if medicineremainder_id:
            filters['medicineremainder_id'] = medicineremainder_id

        # Fetch all matching records
        medicine_reminders = MedicineReminder.objects.filter(**filters).order_by('patient_medication_id', 'created_on')

        # Aggregating reminders by patient_medication_id
        grouped_reminders = {}
        for reminder in medicine_reminders:
            # Group by patient_medication_id
            if reminder.patient_medication_id not in grouped_reminders:
                grouped_reminders[reminder.patient_medication_id] = {
                    'patient_medication_id': reminder.patient_medication_id,
                    'consultation_id': reminder.consultation_id,
                    'patient_id': reminder.patient_id,
                    'reminders': []
                }

            reminder_data = {
                'medicineremainder_id':reminder.medicineremainder_id,
                'date': reminder.date.strftime("%d-%m-%Y"),
                'morning': reminder.morning.strftime("%H:%M") if reminder.morning else None,
                'afternoon': reminder.afternoon.strftime("%H:%M") if reminder.afternoon else None,
                'night': reminder.night.strftime("%H:%M") if reminder.night else None
            }

            grouped_reminders[reminder.patient_medication_id]['reminders'].append(reminder_data)

        # Preparing the final response data
        message_data = list(grouped_reminders.values())

        if message_data:
            response_data['message_code'] = 1000
            response_data['message_text'] = 'Reminders fetched successfully.'
            response_data['message_data'] = message_data
        else:
            response_data['message_code'] = 1001
            response_data['message_text'] = 'No reminders found for the given filters.'

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)


@api_view(["POST"])
def update_medicine_reminder(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    try:
        consultation_id = request.data.get('consultation_id')
        patient_medication_id = request.data.get('patient_medication_id')
        patient_id = request.data.get('patient_id')
        medicine_name = request.data.get('medicine_name')
        reminders = request.data.get('reminders', [])

        if not consultation_id and not patient_medication_id:
            response_data['message_text'] = 'Either Consultation ID or Patient Medication ID is required.'
            return Response(response_data, status=status.HTTP_200_OK)

        if not patient_id:
            response_data['message_text'] = 'Patient ID is required.'
            return Response(response_data, status=status.HTTP_200_OK)

        if not medicine_name:
            response_data['message_text'] = 'Medicine name is required.'
            return Response(response_data, status=status.HTTP_200_OK)

        if not reminders:
            response_data['message_text'] = 'Reminders list is required.'
            return Response(response_data, status=status.HTTP_200_OK)

        existing_reminders = MedicineReminder.objects.filter(
            patient_medication_id=patient_medication_id, consultation_id=consultation_id, is_deleted=0
        )
        existing_reminder_map = {rem.date.strftime('%d-%m-%Y'): rem for rem in existing_reminders}
        received_dates = set(reminder['date'] for reminder in reminders)
        updated_reminders = []

        for reminder in reminders:
            try:
                date = datetime.strptime(reminder['date'], "%d-%m-%Y").date()
                morning = datetime.strptime(reminder['morning'], "%H:%M").time() if reminder['morning'] else None
                afternoon = datetime.strptime(reminder['afternoon'], "%H:%M").time() if reminder['afternoon'] else None
                night = datetime.strptime(reminder['night'], "%H:%M").time() if reminder['night'] else None

                if reminder['date'] in existing_reminder_map:
                    reminder_instance = existing_reminder_map[reminder['date']]
                    reminder_instance.morning = morning
                    reminder_instance.afternoon = afternoon
                    reminder_instance.night = night
                    reminder_instance.save()
                else:
                    reminder_instance = MedicineReminder.objects.create(
                        consultation_id=consultation_id,
                        patient_medication_id=patient_medication_id,
                        patient_id=patient_id,
                        medicine_name=medicine_name,
                        date=date,
                        morning=morning,
                        afternoon=afternoon,
                        night=night,
                    )

                updated_reminders.append(MedicineReminderSerializer(reminder_instance).data)

            except Exception as e:
                debug.append(f"Error updating reminder for date {reminder['date']}: {str(e)}")

        for date_str, reminder_instance in existing_reminder_map.items():
            if date_str not in received_dates:
                reminder_instance.is_deleted = 1
                reminder_instance.save()

        response_data['message_code'] = 1000
        response_data['message_text'] = 'Medicine reminders updated successfully.'
        response_data['message_data'] = updated_reminders

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)


@api_view(["POST"])
def check_medicine_reminder(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'reminder_exists': False,
        'message_debug': debug
    }

    try:
        # Get query parameters
        consultation_id = request.data.get('consultation_id')
        patient_medication_id = request.data.get('patient_medication_id')
        patient_id = request.data.get('patient_id')

        # Construct filter dictionary
        filters = {'is_deleted': 0}
        if consultation_id:
            filters['consultation_id'] = consultation_id
        if patient_medication_id:
            filters['patient_medication_id'] = patient_medication_id
        if patient_id:
            filters['patient_id'] = patient_id

        # Check if any record exists with given filters
        reminder_exists = MedicineReminder.objects.filter(**filters).exists()

        # Prepare response
        response_data['message_code'] = 1000
        response_data['message_text'] = 'Reminder status fetched successfully.'
        response_data['reminder_exists'] = reminder_exists

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)

@api_view(["POST"])
def clear_all_medicine_reminders(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_debug': debug
    }

    try:
        # Get required parameter
        patient_medication_id = request.data.get('patient_medication_id')

        if not patient_medication_id:
            response_data['message_code'] = 1001
            response_data['message_text'] = 'patient_medication_id is required.'
            return Response(response_data, status=status.HTTP_200_OK)

        # Find and update records
        updated_count = MedicineReminder.objects.filter(
            patient_medication_id=patient_medication_id, is_deleted=0
        ).update(is_deleted=1)

        if updated_count > 0:
            response_data['message_code'] = 1000
            response_data['message_text'] = 'All medicine reminders cleared successfully.'
        else:
            response_data['message_code'] = 1002
            response_data['message_text'] = 'No active reminders found for the given patient_medication_id.'

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)

from collections import defaultdict

# @api_view(["GET"])
# def add_medicine_reminder_in_notificationmodel(request):
#     debug = []
#     response_data = {
#         'message_code': 999,
#         'message_text': 'Error occurred.',
#         'message_data': [],
#         'message_debug': debug
#     }

#     try:
#         # Get current date and time
#         current_datetime = datetime.now()
#         current_date = current_datetime.date()

#         # Fetch all medicine reminders for today
#         medicine_reminders = MedicineReminder.objects.filter(is_deleted=0, date=current_date)

#         # Dictionary to group by (patient_id, notification_time) → Use string keys!
#         grouped_reminders = {}
#         notifications = []  # To store notifications for bulk insert

#         for reminder in medicine_reminders:
#             patient_id = reminder.patient_id

#             # Strip seconds & microseconds for accurate comparison
#             morning_time = reminder.morning.replace(second=0, microsecond=0) if reminder.morning else None
#             afternoon_time = reminder.afternoon.replace(second=0, microsecond=0) if reminder.afternoon else None
#             night_time = reminder.night.replace(second=0, microsecond=0) if reminder.night else None

#             # Determine the appropriate time slot
#             if morning_time and time(7, 0, 0) < current_datetime.time() <= time(12, 0, 0):
#                 slot = 'morning'
#                 reminder_time = morning_time
#             elif afternoon_time and time(12, 0, 0) < current_datetime.time() <= time(17, 0, 0):
#                 slot = 'afternoon'
#                 reminder_time = afternoon_time
#             elif night_time and time(17, 0, 0) < current_datetime.time() <= time(23, 59, 59):
#                 slot = 'night'
#                 reminder_time = night_time
#             else:
#                 continue  # Skip if no valid time slot

#             # Combine date & time for notification_time
#             notification_time = datetime.combine(reminder.date, reminder_time)

#             # Generate a **string key** (instead of tuple)
#             key = f"{patient_id}_{notification_time}"

#             # Fetch instruction text
#             try:
#                 medication = TblpatientMedications.objects.get(patient_medication_id=reminder.patient_medication_id)
#                 instruction_id = medication.medicine_instruction_id
#                 instruction_text = TblmedicineInstructions.objects.get(doctor_instruction_id=instruction_id).instruction_text if instruction_id else "No instruction"
#             except TblpatientMedications.DoesNotExist:
#                 instruction_text = "No instruction"
#             except TblmedicineInstructions.DoesNotExist:
#                 instruction_text = "No instruction"

#             # Group reminders by patient & time
#             if key not in grouped_reminders:
#                 grouped_reminders[key] = []

#             grouped_reminders[key].append({
#                 'medicine_name': reminder.medicine_name,
#                 'instruction': instruction_text
#             })

#         # Create notifications for each unique (patient_id, notification_time)
#         for key, medicine_list in grouped_reminders.items():
#             patient_id, notification_time = key.split("_")
#             patient_id = int(patient_id)  # Convert back to int
#             notification_time = datetime.strptime(notification_time, "%Y-%m-%d %H:%M:%S")

#             # Construct notification message
#             notification_body = "Hi, below is the medicine to be taken now:\n"
#             for med in medicine_list:
#                 notification_body += f"- {med['medicine_name']}: {med['instruction']}\n"

#             # Create notification instance (but don't save yet)
#             notification = AddedNotificationCRM(
#                 userId=patient_id,
#                 notification_title="Medicine Reminder for Now",
#                 notification_body=notification_body,
#                 notification_time=notification_time
#             )
#             notifications.append(notification)

#         # Save all notifications in bulk
#         if notifications:
#             AddedNotificationCRM.objects.bulk_create(notifications)

#         # Prepare response
#         if grouped_reminders:
#             response_data['message_code'] = 1000
#             response_data['message_text'] = 'Reminders fetched successfully.'
#             response_data['message_data'] = grouped_reminders
#         else:
#             response_data['message_code'] = 1001
#             response_data['message_text'] = 'No reminders found for the current date and time.'

#     except Exception as e:
#         response_data['message_text'] = str(e)
#         debug.append(str(e))

#     return Response(response_data, status=status.HTTP_200_OK)
import pytz
@api_view(["GET"])
def add_medicine_reminder_in_notificationmodel(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    try:
        # Get current date and time
        IST = pytz.timezone("Asia/Kolkata")  # Indian Standard Time (IST)
        current_datetime = datetime.now(IST)
        current_date = current_datetime.date()

        # Fetch all medicine reminders for today
        medicine_reminders = MedicineReminder.objects.filter(is_deleted=0, date=current_date)

        # Dictionary to group by (patient_id, notification_time) → Use string keys!
        grouped_reminders = {}
        notifications = []  # To store notifications for bulk insert

        for reminder in medicine_reminders:
            patient_id = reminder.patient_id

            # Strip seconds & microseconds for accurate comparison
            morning_time = reminder.morning.replace(second=0, microsecond=0) if reminder.morning else None
            afternoon_time = reminder.afternoon.replace(second=0, microsecond=0) if reminder.afternoon else None
            night_time = reminder.night.replace(second=0, microsecond=0) if reminder.night else None

            # Determine the appropriate time slot
            if morning_time and time(7, 0, 0) <= current_datetime.time() <= time(12, 0, 0):
                slot = 'morning'
                reminder_time = morning_time
            elif afternoon_time and time(12, 0, 0) < current_datetime.time() <= time(17, 0, 0):
                slot = 'afternoon'
                reminder_time = afternoon_time
            elif night_time and time(17, 0, 0) < current_datetime.time() <= time(23, 59, 59):
                slot = 'night'
                reminder_time = night_time
            else:
                continue  # Skip if no valid time slot

            # Combine date & time for notification_time
            notification_time = datetime.combine(reminder.date, reminder_time)

            # Generate a **string key** (instead of tuple)
            key = f"{patient_id}_{notification_time}"

            # Fetch instruction text
            try:
                medication = TblpatientMedications.objects.get(patient_medication_id=reminder.patient_medication_id)
                instruction_id = medication.medicine_instruction_id
                instruction_text = TblmedicineInstructions.objects.get(doctor_instruction_id=instruction_id).instruction_text if instruction_id else "No instruction"
            except TblpatientMedications.DoesNotExist:
                instruction_text = "No instruction"
            except TblmedicineInstructions.DoesNotExist:
                instruction_text = "No instruction"

            # Group reminders by patient & time
            if key not in grouped_reminders:
                grouped_reminders[key] = []

            grouped_reminders[key].append({
                'medicine_name': reminder.medicine_name,
                'instruction': instruction_text
            })

        # Create notifications for each unique (patient_id, notification_time)
        for key, medicine_list in grouped_reminders.items():
            patient_id, notification_time = key.split("_")
            patient_id = int(patient_id)  # Convert back to int
            notification_time = datetime.strptime(notification_time, "%Y-%m-%d %H:%M:%S")

            # Fetch FCM token (registration_id) for the patient
            fcm_device = SavedFCMDevice.objects.filter(userId=patient_id).first()
            registration_id = fcm_device.registration_id if fcm_device else None  # Store as is (even if None)

            # Construct notification message
            notification_body = ""
            for med in medicine_list:
                notification_body += f"- {med['medicine_name']}: {med['instruction']}\n"

            # Create notification instance (but don't save yet)
            notification = AddedNotificationCRM(
                userId=patient_id,
                notification_title="Medicine Reminder",
                notification_body=notification_body,
                notification_time=notification_time,
                fcm_token=registration_id  # Storing the FCM token
            )
            notifications.append(notification)

        # Save all notifications in bulk
        if notifications:
            AddedNotificationCRM.objects.bulk_create(notifications)

        # Prepare response
        if grouped_reminders:
            response_data['message_code'] = 1000
            response_data['message_text'] = 'Reminders fetched successfully and added in motificationmodel.'
            response_data['message_data'] = grouped_reminders
        else:
            response_data['message_code'] = 1001
            response_data['message_text'] = f'No reminders found for the current date and time.{current_datetime}'

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)


@api_view(['POST'])
def add_FCMDevice_for_drishti(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    try:
        data = request.data.copy()

        serializer = SavedFCMDeviceSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            response_data['message_code'] = 1000
            response_data['message_text'] = 'Notification inserted successfully.'
            response_data['message_data'] = serializer.data
        else:
            response_data['message_text'] = 'Invalid data.'
            response_data['message_debug'] = serializer.errors

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)

# @api_view(["GET"])
# def get_current_notifications_tosend(request):
#     debug = []
#     response_data = {
#         'message_code': 999,
#         'message_text': 'Error occurred.',
#         'message_data': [],
#         'message_debug': debug
#     }

#     try:
#         # Get current date and time (considering only hour & minute)
#         current_datetime = datetime.now()
#         current_date = current_datetime.date()
#         current_hour_minute = current_datetime.strftime("%H:%M")  # Format as 'HH:MM'
#         print(current_date)
#         print(current_hour_minute)
#         # Filter notifications for today and matching hour:minute
#         notifications = AddedNotificationCRM.objects.filter(
#             is_deleted=0,
#             notification_time__date=current_date,  # Match today's date
#             notification_time__hour=current_datetime.hour,  # Match hour
#             notification_time__minute=current_datetime.minute  # Match minute
#         )
        
#         # Serialize the notifications
#         notification_list = []
#         for notification in notifications:
#             notification_list.append({
#                 'notification_id': notification.notification_id,
#                 'userId': notification.userId,
#                 'fcm_token': notification.fcm_token,
#                 'notification_title': notification.notification_title,
#                 'notification_body': notification.notification_body,
#                 'notification_time': notification.notification_time.strftime("%Y-%m-%d %H:%M"),  # Show date & time (HH:MM)
#                 'notification_status': notification.notification_status,
#                 'notification_category': notification.notification_category
#             })

#         # Prepare response
#         if notification_list:
#             response_data['message_code'] = 1000
#             response_data['message_text'] = 'Notifications fetched successfully.'
#             response_data['message_data'] = notification_list
#         else:
#             response_data['message_code'] = 1001
#             response_data['message_text'] = 'No notifications found for the current date and time.'

#     except Exception as e:
#         response_data['message_text'] = str(e)
#         debug.append(str(e))

#     return Response(response_data, status=status.HTTP_200_OK)
@api_view(["GET"])
def get_current_notifications_tosend(request):
    IST = pytz.timezone("Asia/Kolkata")  # Indian Standard Time (IST)
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': [],
        'message_debug': debug
    }

    try:
        #  Initialize Firebase Admin SDK if not already initialized
        if not firebase_admin._apps:
            cred = credentials.Certificate('serviceAccountKey.json')
            firebase_admin.initialize_app(cred)

        # Get current date and time (considering only hour & minute)
        current_datetime = datetime.now(IST)
        current_date = current_datetime.date()

        # Filter notifications for today and matching hour:minute
        notifications = AddedNotificationCRM.objects.filter(
            is_deleted=0,
            notification_time__date=current_date,  # Match today's date
            notification_time__hour=current_datetime.hour,  # Match hour
            notification_time__minute=current_datetime.minute  # Match minute
        )

        notification_list = []
        sent_count = 0
        failed_count = 0
        messages = []

        data_message = {"url": "https://drishtis.app/drishti/notification/"}

        for notification in notifications:
            user_id = notification.userId
            fcm_token = notification.fcm_token  # Get FCM token

            # Only send notification if FCM token exists
            if fcm_token:
                try:
                    #  Original logic from your API
                    fcm_message = messaging.Message(
                        data=data_message,
                        notification=messaging.Notification(
                            title=notification.notification_title,
                            body=notification.notification_body
                        ),
                        token=fcm_token
                    )

                    # Send notification
                    response = messaging.send(fcm_message)

                    # Log success
                    sent_count += 1
                    messages.append({
                        'userId': user_id,
                        'status': 'sent',
                        'fcm_response': response
                    })
                except Exception as e:
                    failed_count += 1
                    messages.append({
                        'userId': user_id,
                        'status': 'failed',
                        'error': str(e)
                    })

            notification.notification_status ='1'
            notification.notification_send =datetime.now()
            notification.notification_delivered = datetime.now()
            notification.save()
            # Add notification details to response
            notification_list.append({
                'notification_id': notification.notification_id,
                'userId': user_id,
                'fcm_token': fcm_token,
                'notification_title': notification.notification_title,
                'notification_body': notification.notification_body,
                'notification_time': notification.notification_time.strftime("%Y-%m-%d %H:%M"),
                'notification_status': notification.notification_status,
                'notification_category': notification.notification_category
            })

        # Prepare response
        if notification_list:
            response_data['message_code'] = 1000
            response_data['message_text'] = 'Notifications fetched and sent successfully.'
            response_data['message_data'] = notification_list
            response_data['message_debug'] = {
                'sent_count': sent_count,
                'failed_count': failed_count,
                'messages': messages
            }
        else:
            response_data['message_code'] = 1001
            response_data['message_text'] = 'No notifications found for the current date and time.'

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)


@api_view(["POST"])
def send_fcm_notification(request):
    """
    API to send a notification using Firebase Cloud Messaging (FCM).
    
    Expected JSON Payload:
    {
        "fcm_token": "your_fcm_token_here",
        "title": "Notification Title",
        "body": "Notification Body",
        "data": {"key1": "value1", "key2": "value2"}  # Optional data payload
    }
    """
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': []
    }

    try:
        # Extract request data
        fcm_token = request.data.get("fcm_token")
        title = request.data.get("title", "Default Title")
        body = request.data.get("body", "Default Body")
        data_payload = request.data.get("data", {})

        if not fcm_token:
            response_data["message_text"] = "FCM token is required."
            return Response(response_data, status=status.HTTP_400_BAD_REQUEST)

        # Initialize Firebase Admin SDK (if not already initialized)
        if not firebase_admin._apps:
            cred = credentials.Certificate('serviceAccountKey.json')  # Replace with your JSON key file
            firebase_admin.initialize_app(cred)
        # Create FCM message
        message = messaging.Message(
            notification=messaging.Notification(
                title=title,
                body=body
            ),
            data=data_payload,  # Optional data payload
            token=fcm_token
        )

        # Send notification
        response = messaging.send(message)

        # Prepare success response
        response_data['message_code'] = 1000
        response_data['message_text'] = 'Notification sent successfully.'
        response_data['message_data'] = {'fcm_response': response}

    except Exception as e:
        response_data['message_text'] = str(e)

    return Response(response_data, status=status.HTTP_200_OK)


@api_view(['POST'])
def get_notifications_by_user_id_for_medicineremainder(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': {},
        'message_debug': debug
    }

    user_id = request.data.get('userId', None)

    if not user_id:
        response_data['message_text'] = 'User ID is required.'
        return Response(response_data, status=status.HTTP_200_OK)

    try:

        notifications = AddedNotificationCRM.objects.filter(userId=user_id)

        if not notifications.exists():
            response_data['message_text'] = 'No notifications found for the given user ID.'
        else:
            addednotifications_serializer = AddedNotificationCRMSerializer(notifications, many=True)
            
            response_data['message_code'] = 1000
            response_data['message_text'] = 'Success'
            response_data['message_data'] = addednotifications_serializer.data

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)

@api_view(['POST'])
def update_addednotification_for_medicineremainder(request):
    current_time = datetime.now()
    notification_id = request.data.get('notification_id')
    if notification_id:
        try:
            notification = AddedNotificationCRM.objects.get(notification_id=notification_id)
            notification.notification_status = '2'
            notification.notification_read = current_time
            notification.save()
            
            serializer = AddedNotificationCRMSerializer(notification)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except NotificationCRM.DoesNotExist:
            return Response({"error": "Notification not found"}, status=status.HTTP_404_NOT_FOUND)
    else:
        return Response({"error": "Notification ID not provided"}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def edit_remainder_response(request):
    debug = []
    response_data = {
        'message_code': 999,
        'message_text': 'Error occurred.',
        'message_data': {},
        'message_debug': debug
    }

    # Extract data from request
    patient_id = request.data.get('patient_id')
    date_str = request.data.get('date')  # Expected format: YYYY-MM-DD
    time_str = request.data.get('time')  # Expected format: HH:MM
    response_value = request.data.get('response')  # Boolean: True/False

    if not patient_id or not date_str or not time_str or response_value is None:
        response_data['message_text'] = "patient_id, date, time, and response are required."
        return Response(response_data, status=status.HTTP_400_BAD_REQUEST)

    try:
        # Convert date to correct format
        date_obj = datetime.strptime(date_str, "%Y-%m-%d").date()
        time_obj = datetime.strptime(time_str, "%H:%M").time()  # Extract HH:MM only

        # Filter records matching patient_id and date
        reminders = MedicineReminder.objects.filter(
            patient_id=patient_id,
            date=date_obj,
            is_deleted=0
        )

        if not reminders.exists():
            response_data['message_text'] = "No matching medicine reminder found."
            return Response(response_data, status=status.HTTP_404_NOT_FOUND)

        updated = False

        for reminder in reminders:
            # Check if the time matches any of the fields (morning, afternoon, night)
            if (
                (reminder.morning and reminder.morning.strftime("%H:%M") == time_str) or
                (reminder.afternoon and reminder.afternoon.strftime("%H:%M") == time_str) or
                (reminder.night and reminder.night.strftime("%H:%M") == time_str)
            ):
                # Update remainder_response: 0 for True, 1 for False
                reminder.remainder_response = 0 if response_value else 1
                reminder.save()
                updated = True

        if updated:
            response_data['message_code'] = 1000
            response_data['message_text'] = "Reminder response updated successfully."
        else:
            response_data['message_text'] = "No matching time found in morning, afternoon, or night fields."

    except Exception as e:
        response_data['message_text'] = str(e)
        debug.append(str(e))

    return Response(response_data, status=status.HTTP_200_OK)