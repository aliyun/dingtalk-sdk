// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections;
using System.Collections.Generic;
using System.IO;
using System.Threading.Tasks;

using Tea;
using Tea.Utils;

using AlibabaCloud.SDK.Dingtalkai_global_e_c_1_0.Models;

namespace AlibabaCloud.SDK.Dingtalkai_global_e_c_1_0
{
    public class Client : AlibabaCloud.OpenApiClient.Client
    {

        public Client(AlibabaCloud.OpenApiClient.Models.Config config): base(config)
        {
            string uaInitialEndpoint_ = this._endpoint;
            this._productId = "dingtalk";
            AlibabaCloud.GatewayDingTalk.Client gatewayClient = new AlibabaCloud.GatewayDingTalk.Client();
            this._spi = gatewayClient;
            this._endpointRule = "";
            if (AlibabaCloud.TeaUtil.Common.Empty(_endpoint))
            {
                this._endpoint = "api.dingtalk.com";
            }
            try {
                var uaField_ = typeof(global::AlibabaCloud.OpenApiClient.Client).GetField("_attributeMap",
                    global::System.Reflection.BindingFlags.Instance | global::System.Reflection.BindingFlags.NonPublic | global::System.Reflection.BindingFlags.Public);
                var uaAttributes_ = uaField_ == null ? null : uaField_.GetValue(this);
                var uaKey_ = uaAttributes_ == null ? null : uaAttributes_.GetType().GetProperty("Key");
                var uaMetadata_ = uaKey_ == null ? null : uaKey_.GetValue(uaAttributes_, null) as global::System.Collections.Generic.IDictionary<string, string>;
                if (uaMetadata_ != null && !uaMetadata_.IsReadOnly)
                {
                    var uaVersion_ = global::System.Attribute.GetCustomAttribute(typeof(Client).Assembly,
                        typeof(global::System.Reflection.AssemblyInformationalVersionAttribute)) as global::System.Reflection.AssemblyInformationalVersionAttribute;
                    uaMetadata_["productVersion"] = uaVersion_ == null || string.IsNullOrEmpty(uaVersion_.InformationalVersion) ? "u" : uaVersion_.InformationalVersion;
                    if (string.IsNullOrEmpty(this._endpoint))
                    {
                        uaMetadata_["endpointSource"] = "u";
                    }
                    else
                    {
                        uaMetadata_["endpointSource"] = this._endpoint != uaInitialEndpoint_ ? "l" : "p";
                    }
                }
            }
            catch (global::System.MemberAccessException) { }
            catch (global::System.Security.SecurityException) { }
            catch (global::System.Reflection.TargetInvocationException) { }
        }


        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>业务code回调</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// BusinessCodeCallbackRequest
        /// </param>
        /// <param name="headers">
        /// BusinessCodeCallbackHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// BusinessCodeCallbackResponse
        /// </returns>
        public BusinessCodeCallbackResponse BusinessCodeCallbackWithOptions(BusinessCodeCallbackRequest request, BusinessCodeCallbackHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.BusinessCode))
            {
                body["businessCode"] = request.BusinessCode;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.EventType))
            {
                body["eventType"] = request.EventType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Status))
            {
                body["status"] = request.Status;
            }
            Dictionary<string, string> realHeaders = new Dictionary<string, string>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.CommonHeaders))
            {
                realHeaders = headers.CommonHeaders;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.XAcsDingtalkAccessToken))
            {
                realHeaders["x-acs-dingtalk-access-token"] = AlibabaCloud.TeaUtil.Common.ToJSONString(headers.XAcsDingtalkAccessToken);
            }
            AlibabaCloud.OpenApiClient.Models.OpenApiRequest req = new AlibabaCloud.OpenApiClient.Models.OpenApiRequest
            {
                Headers = realHeaders,
                Body = AlibabaCloud.OpenApiUtil.Client.ParseToMap(body),
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "BusinessCodeCallback",
                Version = "aiGlobalEC_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/aiGlobalEC/businessCode/callback",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<BusinessCodeCallbackResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>业务code回调</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// BusinessCodeCallbackRequest
        /// </param>
        /// <param name="headers">
        /// BusinessCodeCallbackHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// BusinessCodeCallbackResponse
        /// </returns>
        public async Task<BusinessCodeCallbackResponse> BusinessCodeCallbackWithOptionsAsync(BusinessCodeCallbackRequest request, BusinessCodeCallbackHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.BusinessCode))
            {
                body["businessCode"] = request.BusinessCode;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.EventType))
            {
                body["eventType"] = request.EventType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Status))
            {
                body["status"] = request.Status;
            }
            Dictionary<string, string> realHeaders = new Dictionary<string, string>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.CommonHeaders))
            {
                realHeaders = headers.CommonHeaders;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.XAcsDingtalkAccessToken))
            {
                realHeaders["x-acs-dingtalk-access-token"] = AlibabaCloud.TeaUtil.Common.ToJSONString(headers.XAcsDingtalkAccessToken);
            }
            AlibabaCloud.OpenApiClient.Models.OpenApiRequest req = new AlibabaCloud.OpenApiClient.Models.OpenApiRequest
            {
                Headers = realHeaders,
                Body = AlibabaCloud.OpenApiUtil.Client.ParseToMap(body),
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "BusinessCodeCallback",
                Version = "aiGlobalEC_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/aiGlobalEC/businessCode/callback",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<BusinessCodeCallbackResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>业务code回调</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// BusinessCodeCallbackRequest
        /// </param>
        /// 
        /// <returns>
        /// BusinessCodeCallbackResponse
        /// </returns>
        public BusinessCodeCallbackResponse BusinessCodeCallback(BusinessCodeCallbackRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            BusinessCodeCallbackHeaders headers = new BusinessCodeCallbackHeaders();
            return BusinessCodeCallbackWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>业务code回调</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// BusinessCodeCallbackRequest
        /// </param>
        /// 
        /// <returns>
        /// BusinessCodeCallbackResponse
        /// </returns>
        public async Task<BusinessCodeCallbackResponse> BusinessCodeCallbackAsync(BusinessCodeCallbackRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            BusinessCodeCallbackHeaders headers = new BusinessCodeCallbackHeaders();
            return await BusinessCodeCallbackWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>全渠道运营客服tiktok消息接入</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// ConnectionOmniChannelTiktokMessageRequest
        /// </param>
        /// <param name="headers">
        /// ConnectionOmniChannelTiktokMessageHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// ConnectionOmniChannelTiktokMessageResponse
        /// </returns>
        public ConnectionOmniChannelTiktokMessageResponse ConnectionOmniChannelTiktokMessageWithOptions(ConnectionOmniChannelTiktokMessageRequest request, ConnectionOmniChannelTiktokMessageHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.TiktokContentJsonString))
            {
                body["tiktokContentJsonString"] = request.TiktokContentJsonString;
            }
            Dictionary<string, string> realHeaders = new Dictionary<string, string>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.CommonHeaders))
            {
                realHeaders = headers.CommonHeaders;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.XAcsDingtalkAccessToken))
            {
                realHeaders["x-acs-dingtalk-access-token"] = AlibabaCloud.TeaUtil.Common.ToJSONString(headers.XAcsDingtalkAccessToken);
            }
            AlibabaCloud.OpenApiClient.Models.OpenApiRequest req = new AlibabaCloud.OpenApiClient.Models.OpenApiRequest
            {
                Headers = realHeaders,
                Body = AlibabaCloud.OpenApiUtil.Client.ParseToMap(body),
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "ConnectionOmniChannelTiktokMessage",
                Version = "aiGlobalEC_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/aiGlobalEC/omniChannel/tiktok/im/message/process",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<ConnectionOmniChannelTiktokMessageResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>全渠道运营客服tiktok消息接入</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// ConnectionOmniChannelTiktokMessageRequest
        /// </param>
        /// <param name="headers">
        /// ConnectionOmniChannelTiktokMessageHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// ConnectionOmniChannelTiktokMessageResponse
        /// </returns>
        public async Task<ConnectionOmniChannelTiktokMessageResponse> ConnectionOmniChannelTiktokMessageWithOptionsAsync(ConnectionOmniChannelTiktokMessageRequest request, ConnectionOmniChannelTiktokMessageHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.TiktokContentJsonString))
            {
                body["tiktokContentJsonString"] = request.TiktokContentJsonString;
            }
            Dictionary<string, string> realHeaders = new Dictionary<string, string>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.CommonHeaders))
            {
                realHeaders = headers.CommonHeaders;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.XAcsDingtalkAccessToken))
            {
                realHeaders["x-acs-dingtalk-access-token"] = AlibabaCloud.TeaUtil.Common.ToJSONString(headers.XAcsDingtalkAccessToken);
            }
            AlibabaCloud.OpenApiClient.Models.OpenApiRequest req = new AlibabaCloud.OpenApiClient.Models.OpenApiRequest
            {
                Headers = realHeaders,
                Body = AlibabaCloud.OpenApiUtil.Client.ParseToMap(body),
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "ConnectionOmniChannelTiktokMessage",
                Version = "aiGlobalEC_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/aiGlobalEC/omniChannel/tiktok/im/message/process",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<ConnectionOmniChannelTiktokMessageResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>全渠道运营客服tiktok消息接入</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// ConnectionOmniChannelTiktokMessageRequest
        /// </param>
        /// 
        /// <returns>
        /// ConnectionOmniChannelTiktokMessageResponse
        /// </returns>
        public ConnectionOmniChannelTiktokMessageResponse ConnectionOmniChannelTiktokMessage(ConnectionOmniChannelTiktokMessageRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            ConnectionOmniChannelTiktokMessageHeaders headers = new ConnectionOmniChannelTiktokMessageHeaders();
            return ConnectionOmniChannelTiktokMessageWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>全渠道运营客服tiktok消息接入</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// ConnectionOmniChannelTiktokMessageRequest
        /// </param>
        /// 
        /// <returns>
        /// ConnectionOmniChannelTiktokMessageResponse
        /// </returns>
        public async Task<ConnectionOmniChannelTiktokMessageResponse> ConnectionOmniChannelTiktokMessageAsync(ConnectionOmniChannelTiktokMessageRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            ConnectionOmniChannelTiktokMessageHeaders headers = new ConnectionOmniChannelTiktokMessageHeaders();
            return await ConnectionOmniChannelTiktokMessageWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取当前登录用户版本信息</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetLoginUserRequest
        /// </param>
        /// <param name="headers">
        /// GetLoginUserHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// GetLoginUserResponse
        /// </returns>
        public GetLoginUserResponse GetLoginUserWithOptions(GetLoginUserRequest request, GetLoginUserHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.AuthCode))
            {
                body["authCode"] = request.AuthCode;
            }
            Dictionary<string, string> realHeaders = new Dictionary<string, string>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.CommonHeaders))
            {
                realHeaders = headers.CommonHeaders;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.XAcsDingtalkAccessToken))
            {
                realHeaders["x-acs-dingtalk-access-token"] = AlibabaCloud.TeaUtil.Common.ToJSONString(headers.XAcsDingtalkAccessToken);
            }
            AlibabaCloud.OpenApiClient.Models.OpenApiRequest req = new AlibabaCloud.OpenApiClient.Models.OpenApiRequest
            {
                Headers = realHeaders,
                Body = AlibabaCloud.OpenApiUtil.Client.ParseToMap(body),
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "GetLoginUser",
                Version = "aiGlobalEC_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/aiGlobalEC/authCode/getLoginUser",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<GetLoginUserResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取当前登录用户版本信息</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetLoginUserRequest
        /// </param>
        /// <param name="headers">
        /// GetLoginUserHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// GetLoginUserResponse
        /// </returns>
        public async Task<GetLoginUserResponse> GetLoginUserWithOptionsAsync(GetLoginUserRequest request, GetLoginUserHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.AuthCode))
            {
                body["authCode"] = request.AuthCode;
            }
            Dictionary<string, string> realHeaders = new Dictionary<string, string>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.CommonHeaders))
            {
                realHeaders = headers.CommonHeaders;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.XAcsDingtalkAccessToken))
            {
                realHeaders["x-acs-dingtalk-access-token"] = AlibabaCloud.TeaUtil.Common.ToJSONString(headers.XAcsDingtalkAccessToken);
            }
            AlibabaCloud.OpenApiClient.Models.OpenApiRequest req = new AlibabaCloud.OpenApiClient.Models.OpenApiRequest
            {
                Headers = realHeaders,
                Body = AlibabaCloud.OpenApiUtil.Client.ParseToMap(body),
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "GetLoginUser",
                Version = "aiGlobalEC_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/aiGlobalEC/authCode/getLoginUser",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<GetLoginUserResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取当前登录用户版本信息</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetLoginUserRequest
        /// </param>
        /// 
        /// <returns>
        /// GetLoginUserResponse
        /// </returns>
        public GetLoginUserResponse GetLoginUser(GetLoginUserRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            GetLoginUserHeaders headers = new GetLoginUserHeaders();
            return GetLoginUserWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取当前登录用户版本信息</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetLoginUserRequest
        /// </param>
        /// 
        /// <returns>
        /// GetLoginUserResponse
        /// </returns>
        public async Task<GetLoginUserResponse> GetLoginUserAsync(GetLoginUserRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            GetLoginUserHeaders headers = new GetLoginUserHeaders();
            return await GetLoginUserWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>提供给HHO的异步回调接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// HhoCallBackRequest
        /// </param>
        /// <param name="headers">
        /// HhoCallBackHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// HhoCallBackResponse
        /// </returns>
        public HhoCallBackResponse HhoCallBackWithOptions(HhoCallBackRequest request, HhoCallBackHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Data))
            {
                body["data"] = request.Data;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.DtNotificationId))
            {
                body["dtNotificationId"] = request.DtNotificationId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ShopId))
            {
                body["shopId"] = request.ShopId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Timestamp))
            {
                body["timestamp"] = request.Timestamp;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Type))
            {
                body["type"] = request.Type;
            }
            Dictionary<string, string> realHeaders = new Dictionary<string, string>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.CommonHeaders))
            {
                realHeaders = headers.CommonHeaders;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.XAcsDingtalkAccessToken))
            {
                realHeaders["x-acs-dingtalk-access-token"] = AlibabaCloud.TeaUtil.Common.ToJSONString(headers.XAcsDingtalkAccessToken);
            }
            AlibabaCloud.OpenApiClient.Models.OpenApiRequest req = new AlibabaCloud.OpenApiClient.Models.OpenApiRequest
            {
                Headers = realHeaders,
                Body = AlibabaCloud.OpenApiUtil.Client.ParseToMap(body),
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "HhoCallBack",
                Version = "aiGlobalEC_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/aiGlobalEC/hho/callback",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<HhoCallBackResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>提供给HHO的异步回调接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// HhoCallBackRequest
        /// </param>
        /// <param name="headers">
        /// HhoCallBackHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// HhoCallBackResponse
        /// </returns>
        public async Task<HhoCallBackResponse> HhoCallBackWithOptionsAsync(HhoCallBackRequest request, HhoCallBackHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Data))
            {
                body["data"] = request.Data;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.DtNotificationId))
            {
                body["dtNotificationId"] = request.DtNotificationId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ShopId))
            {
                body["shopId"] = request.ShopId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Timestamp))
            {
                body["timestamp"] = request.Timestamp;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Type))
            {
                body["type"] = request.Type;
            }
            Dictionary<string, string> realHeaders = new Dictionary<string, string>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.CommonHeaders))
            {
                realHeaders = headers.CommonHeaders;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.XAcsDingtalkAccessToken))
            {
                realHeaders["x-acs-dingtalk-access-token"] = AlibabaCloud.TeaUtil.Common.ToJSONString(headers.XAcsDingtalkAccessToken);
            }
            AlibabaCloud.OpenApiClient.Models.OpenApiRequest req = new AlibabaCloud.OpenApiClient.Models.OpenApiRequest
            {
                Headers = realHeaders,
                Body = AlibabaCloud.OpenApiUtil.Client.ParseToMap(body),
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "HhoCallBack",
                Version = "aiGlobalEC_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/aiGlobalEC/hho/callback",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<HhoCallBackResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>提供给HHO的异步回调接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// HhoCallBackRequest
        /// </param>
        /// 
        /// <returns>
        /// HhoCallBackResponse
        /// </returns>
        public HhoCallBackResponse HhoCallBack(HhoCallBackRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            HhoCallBackHeaders headers = new HhoCallBackHeaders();
            return HhoCallBackWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>提供给HHO的异步回调接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// HhoCallBackRequest
        /// </param>
        /// 
        /// <returns>
        /// HhoCallBackResponse
        /// </returns>
        public async Task<HhoCallBackResponse> HhoCallBackAsync(HhoCallBackRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            HhoCallBackHeaders headers = new HhoCallBackHeaders();
            return await HhoCallBackWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>刊登的对外开放Api</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// LaunchRequest
        /// </param>
        /// <param name="headers">
        /// LaunchHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// LaunchResponse
        /// </returns>
        public LaunchResponse LaunchWithOptions(LaunchRequest request, LaunchHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Description))
            {
                body["description"] = request.Description;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ImageUrls))
            {
                body["imageUrls"] = request.ImageUrls;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Platform))
            {
                body["platform"] = request.Platform;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ProductName))
            {
                body["productName"] = request.ProductName;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SellingPoints))
            {
                body["sellingPoints"] = request.SellingPoints;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SourceData))
            {
                body["sourceData"] = request.SourceData;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Variants))
            {
                body["variants"] = request.Variants;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.VideoUrls))
            {
                body["videoUrls"] = request.VideoUrls;
            }
            Dictionary<string, string> realHeaders = new Dictionary<string, string>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.CommonHeaders))
            {
                realHeaders = headers.CommonHeaders;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.XAcsDingtalkAccessToken))
            {
                realHeaders["x-acs-dingtalk-access-token"] = AlibabaCloud.TeaUtil.Common.ToJSONString(headers.XAcsDingtalkAccessToken);
            }
            AlibabaCloud.OpenApiClient.Models.OpenApiRequest req = new AlibabaCloud.OpenApiClient.Models.OpenApiRequest
            {
                Headers = realHeaders,
                Body = AlibabaCloud.OpenApiUtil.Client.ParseToMap(body),
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "Launch",
                Version = "aiGlobalEC_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/aiGlobalEC/launch",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<LaunchResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>刊登的对外开放Api</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// LaunchRequest
        /// </param>
        /// <param name="headers">
        /// LaunchHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// LaunchResponse
        /// </returns>
        public async Task<LaunchResponse> LaunchWithOptionsAsync(LaunchRequest request, LaunchHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Description))
            {
                body["description"] = request.Description;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ImageUrls))
            {
                body["imageUrls"] = request.ImageUrls;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Platform))
            {
                body["platform"] = request.Platform;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ProductName))
            {
                body["productName"] = request.ProductName;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SellingPoints))
            {
                body["sellingPoints"] = request.SellingPoints;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SourceData))
            {
                body["sourceData"] = request.SourceData;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Variants))
            {
                body["variants"] = request.Variants;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.VideoUrls))
            {
                body["videoUrls"] = request.VideoUrls;
            }
            Dictionary<string, string> realHeaders = new Dictionary<string, string>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.CommonHeaders))
            {
                realHeaders = headers.CommonHeaders;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.XAcsDingtalkAccessToken))
            {
                realHeaders["x-acs-dingtalk-access-token"] = AlibabaCloud.TeaUtil.Common.ToJSONString(headers.XAcsDingtalkAccessToken);
            }
            AlibabaCloud.OpenApiClient.Models.OpenApiRequest req = new AlibabaCloud.OpenApiClient.Models.OpenApiRequest
            {
                Headers = realHeaders,
                Body = AlibabaCloud.OpenApiUtil.Client.ParseToMap(body),
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "Launch",
                Version = "aiGlobalEC_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/aiGlobalEC/launch",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<LaunchResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>刊登的对外开放Api</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// LaunchRequest
        /// </param>
        /// 
        /// <returns>
        /// LaunchResponse
        /// </returns>
        public LaunchResponse Launch(LaunchRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            LaunchHeaders headers = new LaunchHeaders();
            return LaunchWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>刊登的对外开放Api</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// LaunchRequest
        /// </param>
        /// 
        /// <returns>
        /// LaunchResponse
        /// </returns>
        public async Task<LaunchResponse> LaunchAsync(LaunchRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            LaunchHeaders headers = new LaunchHeaders();
            return await LaunchWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>根据businessCode查询商品图片信息</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryBusinessCodeInfoRequest
        /// </param>
        /// <param name="headers">
        /// QueryBusinessCodeInfoHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryBusinessCodeInfoResponse
        /// </returns>
        public QueryBusinessCodeInfoResponse QueryBusinessCodeInfoWithOptions(QueryBusinessCodeInfoRequest request, QueryBusinessCodeInfoHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.BusinessCode))
            {
                body["businessCode"] = request.BusinessCode;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.EventType))
            {
                body["eventType"] = request.EventType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Status))
            {
                body["status"] = request.Status;
            }
            Dictionary<string, string> realHeaders = new Dictionary<string, string>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.CommonHeaders))
            {
                realHeaders = headers.CommonHeaders;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.XAcsDingtalkAccessToken))
            {
                realHeaders["x-acs-dingtalk-access-token"] = AlibabaCloud.TeaUtil.Common.ToJSONString(headers.XAcsDingtalkAccessToken);
            }
            AlibabaCloud.OpenApiClient.Models.OpenApiRequest req = new AlibabaCloud.OpenApiClient.Models.OpenApiRequest
            {
                Headers = realHeaders,
                Body = AlibabaCloud.OpenApiUtil.Client.ParseToMap(body),
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "QueryBusinessCodeInfo",
                Version = "aiGlobalEC_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/aiGlobalEC/businessCode/queryInfo",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryBusinessCodeInfoResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>根据businessCode查询商品图片信息</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryBusinessCodeInfoRequest
        /// </param>
        /// <param name="headers">
        /// QueryBusinessCodeInfoHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryBusinessCodeInfoResponse
        /// </returns>
        public async Task<QueryBusinessCodeInfoResponse> QueryBusinessCodeInfoWithOptionsAsync(QueryBusinessCodeInfoRequest request, QueryBusinessCodeInfoHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.BusinessCode))
            {
                body["businessCode"] = request.BusinessCode;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.EventType))
            {
                body["eventType"] = request.EventType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Status))
            {
                body["status"] = request.Status;
            }
            Dictionary<string, string> realHeaders = new Dictionary<string, string>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.CommonHeaders))
            {
                realHeaders = headers.CommonHeaders;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.XAcsDingtalkAccessToken))
            {
                realHeaders["x-acs-dingtalk-access-token"] = AlibabaCloud.TeaUtil.Common.ToJSONString(headers.XAcsDingtalkAccessToken);
            }
            AlibabaCloud.OpenApiClient.Models.OpenApiRequest req = new AlibabaCloud.OpenApiClient.Models.OpenApiRequest
            {
                Headers = realHeaders,
                Body = AlibabaCloud.OpenApiUtil.Client.ParseToMap(body),
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "QueryBusinessCodeInfo",
                Version = "aiGlobalEC_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/aiGlobalEC/businessCode/queryInfo",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryBusinessCodeInfoResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>根据businessCode查询商品图片信息</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryBusinessCodeInfoRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryBusinessCodeInfoResponse
        /// </returns>
        public QueryBusinessCodeInfoResponse QueryBusinessCodeInfo(QueryBusinessCodeInfoRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryBusinessCodeInfoHeaders headers = new QueryBusinessCodeInfoHeaders();
            return QueryBusinessCodeInfoWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>根据businessCode查询商品图片信息</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryBusinessCodeInfoRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryBusinessCodeInfoResponse
        /// </returns>
        public async Task<QueryBusinessCodeInfoResponse> QueryBusinessCodeInfoAsync(QueryBusinessCodeInfoRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryBusinessCodeInfoHeaders headers = new QueryBusinessCodeInfoHeaders();
            return await QueryBusinessCodeInfoWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>全渠道AI表格业务信息</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryNotableInfoRequest
        /// </param>
        /// <param name="headers">
        /// QueryNotableInfoHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryNotableInfoResponse
        /// </returns>
        public QueryNotableInfoResponse QueryNotableInfoWithOptions(QueryNotableInfoRequest request, QueryNotableInfoHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> query = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SceneCode))
            {
                query["sceneCode"] = request.SceneCode;
            }
            Dictionary<string, string> realHeaders = new Dictionary<string, string>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.CommonHeaders))
            {
                realHeaders = headers.CommonHeaders;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.XAcsDingtalkAccessToken))
            {
                realHeaders["x-acs-dingtalk-access-token"] = AlibabaCloud.TeaUtil.Common.ToJSONString(headers.XAcsDingtalkAccessToken);
            }
            AlibabaCloud.OpenApiClient.Models.OpenApiRequest req = new AlibabaCloud.OpenApiClient.Models.OpenApiRequest
            {
                Headers = realHeaders,
                Query = AlibabaCloud.OpenApiUtil.Client.Query(query),
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "QueryNotableInfo",
                Version = "aiGlobalEC_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/aiGlobalEC/omniChannel/notable",
                Method = "GET",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryNotableInfoResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>全渠道AI表格业务信息</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryNotableInfoRequest
        /// </param>
        /// <param name="headers">
        /// QueryNotableInfoHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryNotableInfoResponse
        /// </returns>
        public async Task<QueryNotableInfoResponse> QueryNotableInfoWithOptionsAsync(QueryNotableInfoRequest request, QueryNotableInfoHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> query = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SceneCode))
            {
                query["sceneCode"] = request.SceneCode;
            }
            Dictionary<string, string> realHeaders = new Dictionary<string, string>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.CommonHeaders))
            {
                realHeaders = headers.CommonHeaders;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.XAcsDingtalkAccessToken))
            {
                realHeaders["x-acs-dingtalk-access-token"] = AlibabaCloud.TeaUtil.Common.ToJSONString(headers.XAcsDingtalkAccessToken);
            }
            AlibabaCloud.OpenApiClient.Models.OpenApiRequest req = new AlibabaCloud.OpenApiClient.Models.OpenApiRequest
            {
                Headers = realHeaders,
                Query = AlibabaCloud.OpenApiUtil.Client.Query(query),
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "QueryNotableInfo",
                Version = "aiGlobalEC_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/aiGlobalEC/omniChannel/notable",
                Method = "GET",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryNotableInfoResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>全渠道AI表格业务信息</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryNotableInfoRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryNotableInfoResponse
        /// </returns>
        public QueryNotableInfoResponse QueryNotableInfo(QueryNotableInfoRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryNotableInfoHeaders headers = new QueryNotableInfoHeaders();
            return QueryNotableInfoWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>全渠道AI表格业务信息</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryNotableInfoRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryNotableInfoResponse
        /// </returns>
        public async Task<QueryNotableInfoResponse> QueryNotableInfoAsync(QueryNotableInfoRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryNotableInfoHeaders headers = new QueryNotableInfoHeaders();
            return await QueryNotableInfoWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>平台店铺授权回调</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// TiktokShopAuthCallbackRequest
        /// </param>
        /// <param name="headers">
        /// TiktokShopAuthCallbackHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// TiktokShopAuthCallbackResponse
        /// </returns>
        public TiktokShopAuthCallbackResponse TiktokShopAuthCallbackWithOptions(TiktokShopAuthCallbackRequest request, TiktokShopAuthCallbackHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SellerType))
            {
                body["sellerType"] = request.SellerType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ShopId))
            {
                body["shopId"] = request.ShopId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ShopName))
            {
                body["shopName"] = request.ShopName;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ShopRegion))
            {
                body["shopRegion"] = request.ShopRegion;
            }
            Dictionary<string, string> realHeaders = new Dictionary<string, string>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.CommonHeaders))
            {
                realHeaders = headers.CommonHeaders;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.XAcsDingtalkAccessToken))
            {
                realHeaders["x-acs-dingtalk-access-token"] = AlibabaCloud.TeaUtil.Common.ToJSONString(headers.XAcsDingtalkAccessToken);
            }
            AlibabaCloud.OpenApiClient.Models.OpenApiRequest req = new AlibabaCloud.OpenApiClient.Models.OpenApiRequest
            {
                Headers = realHeaders,
                Body = AlibabaCloud.OpenApiUtil.Client.ParseToMap(body),
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "TiktokShopAuthCallback",
                Version = "aiGlobalEC_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/aiGlobalEC/omniChannel/tiktok/shop/authCallback",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<TiktokShopAuthCallbackResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>平台店铺授权回调</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// TiktokShopAuthCallbackRequest
        /// </param>
        /// <param name="headers">
        /// TiktokShopAuthCallbackHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// TiktokShopAuthCallbackResponse
        /// </returns>
        public async Task<TiktokShopAuthCallbackResponse> TiktokShopAuthCallbackWithOptionsAsync(TiktokShopAuthCallbackRequest request, TiktokShopAuthCallbackHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SellerType))
            {
                body["sellerType"] = request.SellerType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ShopId))
            {
                body["shopId"] = request.ShopId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ShopName))
            {
                body["shopName"] = request.ShopName;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ShopRegion))
            {
                body["shopRegion"] = request.ShopRegion;
            }
            Dictionary<string, string> realHeaders = new Dictionary<string, string>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.CommonHeaders))
            {
                realHeaders = headers.CommonHeaders;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.XAcsDingtalkAccessToken))
            {
                realHeaders["x-acs-dingtalk-access-token"] = AlibabaCloud.TeaUtil.Common.ToJSONString(headers.XAcsDingtalkAccessToken);
            }
            AlibabaCloud.OpenApiClient.Models.OpenApiRequest req = new AlibabaCloud.OpenApiClient.Models.OpenApiRequest
            {
                Headers = realHeaders,
                Body = AlibabaCloud.OpenApiUtil.Client.ParseToMap(body),
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "TiktokShopAuthCallback",
                Version = "aiGlobalEC_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/aiGlobalEC/omniChannel/tiktok/shop/authCallback",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<TiktokShopAuthCallbackResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>平台店铺授权回调</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// TiktokShopAuthCallbackRequest
        /// </param>
        /// 
        /// <returns>
        /// TiktokShopAuthCallbackResponse
        /// </returns>
        public TiktokShopAuthCallbackResponse TiktokShopAuthCallback(TiktokShopAuthCallbackRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            TiktokShopAuthCallbackHeaders headers = new TiktokShopAuthCallbackHeaders();
            return TiktokShopAuthCallbackWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>平台店铺授权回调</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// TiktokShopAuthCallbackRequest
        /// </param>
        /// 
        /// <returns>
        /// TiktokShopAuthCallbackResponse
        /// </returns>
        public async Task<TiktokShopAuthCallbackResponse> TiktokShopAuthCallbackAsync(TiktokShopAuthCallbackRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            TiktokShopAuthCallbackHeaders headers = new TiktokShopAuthCallbackHeaders();
            return await TiktokShopAuthCallbackWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>全渠道运营Tiktok的Webhook信息写入</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// TiktokWebhookProcessRequest
        /// </param>
        /// <param name="headers">
        /// TiktokWebhookProcessHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// TiktokWebhookProcessResponse
        /// </returns>
        public TiktokWebhookProcessResponse TiktokWebhookProcessWithOptions(TiktokWebhookProcessRequest request, TiktokWebhookProcessHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.TiktokContentJsonString))
            {
                body["tiktokContentJsonString"] = request.TiktokContentJsonString;
            }
            Dictionary<string, string> realHeaders = new Dictionary<string, string>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.CommonHeaders))
            {
                realHeaders = headers.CommonHeaders;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.XAcsDingtalkAccessToken))
            {
                realHeaders["x-acs-dingtalk-access-token"] = AlibabaCloud.TeaUtil.Common.ToJSONString(headers.XAcsDingtalkAccessToken);
            }
            AlibabaCloud.OpenApiClient.Models.OpenApiRequest req = new AlibabaCloud.OpenApiClient.Models.OpenApiRequest
            {
                Headers = realHeaders,
                Body = AlibabaCloud.OpenApiUtil.Client.ParseToMap(body),
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "TiktokWebhookProcess",
                Version = "aiGlobalEC_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/aiGlobalEC/omniChannel/tiktok/webhook/process",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<TiktokWebhookProcessResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>全渠道运营Tiktok的Webhook信息写入</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// TiktokWebhookProcessRequest
        /// </param>
        /// <param name="headers">
        /// TiktokWebhookProcessHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// TiktokWebhookProcessResponse
        /// </returns>
        public async Task<TiktokWebhookProcessResponse> TiktokWebhookProcessWithOptionsAsync(TiktokWebhookProcessRequest request, TiktokWebhookProcessHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.TiktokContentJsonString))
            {
                body["tiktokContentJsonString"] = request.TiktokContentJsonString;
            }
            Dictionary<string, string> realHeaders = new Dictionary<string, string>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.CommonHeaders))
            {
                realHeaders = headers.CommonHeaders;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(headers.XAcsDingtalkAccessToken))
            {
                realHeaders["x-acs-dingtalk-access-token"] = AlibabaCloud.TeaUtil.Common.ToJSONString(headers.XAcsDingtalkAccessToken);
            }
            AlibabaCloud.OpenApiClient.Models.OpenApiRequest req = new AlibabaCloud.OpenApiClient.Models.OpenApiRequest
            {
                Headers = realHeaders,
                Body = AlibabaCloud.OpenApiUtil.Client.ParseToMap(body),
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "TiktokWebhookProcess",
                Version = "aiGlobalEC_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/aiGlobalEC/omniChannel/tiktok/webhook/process",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<TiktokWebhookProcessResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>全渠道运营Tiktok的Webhook信息写入</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// TiktokWebhookProcessRequest
        /// </param>
        /// 
        /// <returns>
        /// TiktokWebhookProcessResponse
        /// </returns>
        public TiktokWebhookProcessResponse TiktokWebhookProcess(TiktokWebhookProcessRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            TiktokWebhookProcessHeaders headers = new TiktokWebhookProcessHeaders();
            return TiktokWebhookProcessWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>全渠道运营Tiktok的Webhook信息写入</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// TiktokWebhookProcessRequest
        /// </param>
        /// 
        /// <returns>
        /// TiktokWebhookProcessResponse
        /// </returns>
        public async Task<TiktokWebhookProcessResponse> TiktokWebhookProcessAsync(TiktokWebhookProcessRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            TiktokWebhookProcessHeaders headers = new TiktokWebhookProcessHeaders();
            return await TiktokWebhookProcessWithOptionsAsync(request, headers, runtime);
        }

    }
}
