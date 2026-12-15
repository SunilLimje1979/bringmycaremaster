from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
     ######################### Medicines Instruction ############################
     path("get_medicine_instruction",get_medicine_instruction,name='get_medicine_instruction'),
     path("delete_medicine_instruction",delete_medicine_instruction,name='delete_medicine_instruction'),
     path("insert_medicine_instruction",insert_medicine_instruction,name='insert_medicine_instruction'),
     path("update_medicine_instruction",update_medicine_instruction,name='update_medicine_instruction'),
     path("get_medicine_instructionsbydoctorId",get_medicine_instructionsbydoctorId,name='get_medicine_instructionsbydoctorId'),
     

     ######################### Data Code Master ############################
     path("get_datacodemaster",get_datacodemaster,name='get_datacodemaster'),
     path("insert_datacodemaster",insert_datacodemaster,name='insert_datacodemaster'),
     path("update_datacodemaster",update_datacodemaster,name='update_datacodemaster'),
     path("delete_datacodemaster",delete_datacodemaster,name='delete_datacodemaster'),
     
     path("get_datacodemaster_byname",get_datacodemaster_byname,name='get_datacodemaster_byname'),
     path("get_datacodemaster_by_name_and_doctor/",get_datacodemaster_by_name_and_doctor),
     path("update_datacodemaster_byid/",update_datacodemaster_byid),
     path('login/',login,name='login'),
     path("insert_lead/",insert_lead,name='insert_lead'),
     path('get_all_leads/',get_all_leads,name='get_all_leads'),
     path('get_lead_by_id/',get_lead_by_id,name='get_lead_by_id'),
     path('update_lead/',update_lead,name='update_lead'),
     path('get_leads_by_handler_or_by_id/',get_leads_by_handler_or_by_id,name='get_leads_by_handler_or_by_id'),
     path('insert_lead_followup/',insert_lead_followup,name='insert_lead_followup'),
     path('insert_lead_followup/',insert_lead_followup,name='insert_lead_followup'),
     path('get_followups_by_lead_id/',get_followups_by_lead_id,name='get_followups_by_lead_id'),
     path('get_all_countries/',get_all_countries,name='get_all_countries'),
     path('get_country_by_id/',get_country_by_id,name='get_country_by_id'),
     path('get_all_states/',get_all_states,name='get_all_states'),
     path('get_state_by_id/',get_state_by_id,name='get_state_by_id'),
     path('get_states_by_country_id/',get_states_by_country_id,name='get_states_by_country_id'),
     path('get_cities_by_state_id/',get_cities_by_state_id,name='get_cities_by_state_id'),
     path('get_city_by_id/',get_city_by_id,name='get_city_by_id'),
     path('get_cities_by_state_and_country/',get_cities_by_state_and_country,name='get_cities_by_state_and_country'),
     path('get_followups_by_user_and_app/',get_followups_by_user_and_app,name='get_followups_by_user_and_app'),
     path('get_all_Authusers/',get_all_Authusers,name='get_all_Authusers'),
     path('insert_doctor_subscription/',insert_doctor_subscription,name='insert_doctor_subscription'),
     path('get_all_master_subscriptions/',get_all_master_subscriptions,name='get_all_master_subscriptions'),
     path('validate_subscription/',validate_subscription,name='validate_subscription'),
     path('insert_custom_fcm_device/', InsertCustomFcmDevice, name='insert_custom_fcm_device'),
     # path('send_custom_fcm_message/', send_custom_fcm_message, name='send_custom_fcm_message'),
     path('check_follow_up_reminders/', check_follow_up_reminders, name='check_follow_up_reminders'),
     path('notification-crm/', insert_notification, name='notification-crm-create'),
     path('get_notifications_by_user_id/', get_notifications_by_user_id, name='get_notifications_by_user_id'),
     path('update_notification/', update_notification, name='update_notification'),
     path('get_crmuser_details/',get_crmuser_details,name='get_crmuser_details'),

     ####################Deal Api#######################
     path('get_deal_categories/',get_deal_categories,name='get_deal_categories'),
     path('insert_deal_and_publish_details/',insert_deal_and_publish_details,name='insert_deal_and_publish_details'),
     path('insert_deal_category_links/',insert_deal_category_links,name='insert_deal_category_links'),
     path('get_active_deals/',get_active_deals,name='get_active_deals'), 
     path('get_deal_details_by_deal_id/',get_deal_details_by_deal_id,name='get_deal_details_by_deal_id'),
     path('update_deal/',update_deal,name='update_deal'),
     path('insert_publish_details/',insert_publish_details,name='insert_publish_details'),
     path('filter_deals/',filter_deals,name='filter_deals'),
     path('get_active_deals_by_visible_to/',get_active_deals_by_visible_to,name='get_active_deals_by_visible_to'),
     path('insert_deal_action/',insert_deal_action,name='insert_deal_action'),
     path('update_deal_action_type_by_DealactionId/',update_deal_action_type_by_DealactionId,name='update_deal_action_type_by_DealactionId'),
     

     path('subscription_history/',subscription_history,name='subscription_history'),
     path('extend_doctor_subscription/',extend_doctor_subscription,name='extend_doctor_subscription'),

     path('insert_death_certificate_details/',insert_death_certificate_details,name='insert_death_certificate_details'),
     path('generate_death_certificate_pdf/',generate_death_certificate_pdf,name='generate_death_certificate_pdf'),
     path('update_death_certificate_details/',update_death_certificate_details,name='update_death_certificate_details'),


     path('get_all_certificate_masters/',get_all_certificate_masters,name='get_all_certificate_masters'),
     path('insert_certificate_issue/',insert_certificate_issue,name='insert_certificate_issue'),
     path('update_certificate_issue/',update_certificate_issue,name='update_certificate_issue'),
     path('generate_certificate_issue_pdf/',generate_certificate_issue_pdf,name='generate_certificate_issue_pdf'),
     path('get_certificate_issue_details_by_patientid/',get_certificate_issue_details_by_patientid,name='get_certificate_issue_details_by_patientid'),
     
     ##################MedicineRemainder############################
     path('insert_medicine_reminder/' , insert_medicine_reminder , name='insert_medicine_reminder'),
     path('get_medicine_reminder/' , get_medicine_reminder , name='get_medicine_reminder'),
     path('add_medicine_reminder_in_notificationmodel/',add_medicine_reminder_in_notificationmodel,name='add_medicine_reminder_in_notificationmodel'),
     path('update_medicine_reminder/', update_medicine_reminder , name='update_medicine_reminder'),
     path('check_medicine_reminder/',check_medicine_reminder,name='check_medicine_reminder'),
     path('clear_all_medicine_reminders/',clear_all_medicine_reminders,name='clear_all_medicine_reminders'),
     path('add_FCMDevice_for_drishti/',add_FCMDevice_for_drishti,name='add_FCMDevice_for_drishti'),
     path('get_current_notifications_tosend/',get_current_notifications_tosend,name='get_current_notifications_tosend'),
     path('send_fcm_notification/',send_fcm_notification,name='send_fcm_notification'),
     path('get_notifications_by_user_id_for_medicineremainder/',get_notifications_by_user_id_for_medicineremainder,name='get_notifications_by_user_id_for_medicineremainder'),
     path('update_addednotification_for_medicineremainder/',update_addednotification_for_medicineremainder,name='update_addednotification_for_medicineremainder'),
     path('edit_remainder_response/',edit_remainder_response,name='edit_remainder_response'),
     path('add_FCMDevice_for_bringmycare/', add_FCMDevice_for_drishti, name='add_FCMDevice_for_bringmycare'),

]