// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections;
using System.Collections.Generic;
using System.IO;
using System.Threading.Tasks;

using Tea;
using Tea.Utils;

using AlibabaCloud.SDK.Dingtalkalgo_1_0.Models;

namespace AlibabaCloud.SDK.Dingtalkalgo_1_0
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
        /// <para>自然语言处理之关键词识别</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// NlpWordDistinguishRequest
        /// </param>
        /// <param name="headers">
        /// NlpWordDistinguishHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// NlpWordDistinguishResponse
        /// </returns>
        public NlpWordDistinguishResponse NlpWordDistinguishWithOptions(NlpWordDistinguishRequest request, NlpWordDistinguishHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.AttachExtractDecisionInfo))
            {
                body["attachExtractDecisionInfo"] = request.AttachExtractDecisionInfo;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.IsvAppId))
            {
                body["isvAppId"] = request.IsvAppId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Text))
            {
                body["text"] = request.Text;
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
                Action = "NlpWordDistinguish",
                Version = "algo_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/algo/okrs/keywords/extract",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<NlpWordDistinguishResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>自然语言处理之关键词识别</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// NlpWordDistinguishRequest
        /// </param>
        /// <param name="headers">
        /// NlpWordDistinguishHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// NlpWordDistinguishResponse
        /// </returns>
        public async Task<NlpWordDistinguishResponse> NlpWordDistinguishWithOptionsAsync(NlpWordDistinguishRequest request, NlpWordDistinguishHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.AttachExtractDecisionInfo))
            {
                body["attachExtractDecisionInfo"] = request.AttachExtractDecisionInfo;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.IsvAppId))
            {
                body["isvAppId"] = request.IsvAppId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Text))
            {
                body["text"] = request.Text;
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
                Action = "NlpWordDistinguish",
                Version = "algo_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/algo/okrs/keywords/extract",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<NlpWordDistinguishResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>自然语言处理之关键词识别</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// NlpWordDistinguishRequest
        /// </param>
        /// 
        /// <returns>
        /// NlpWordDistinguishResponse
        /// </returns>
        public NlpWordDistinguishResponse NlpWordDistinguish(NlpWordDistinguishRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            NlpWordDistinguishHeaders headers = new NlpWordDistinguishHeaders();
            return NlpWordDistinguishWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>自然语言处理之关键词识别</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// NlpWordDistinguishRequest
        /// </param>
        /// 
        /// <returns>
        /// NlpWordDistinguishResponse
        /// </returns>
        public async Task<NlpWordDistinguishResponse> NlpWordDistinguishAsync(NlpWordDistinguishRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            NlpWordDistinguishHeaders headers = new NlpWordDistinguishHeaders();
            return await NlpWordDistinguishWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>Okr内容推荐</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// OkrOpenRecommendRequest
        /// </param>
        /// <param name="headers">
        /// OkrOpenRecommendHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// OkrOpenRecommendResponse
        /// </returns>
        public OkrOpenRecommendResponse OkrOpenRecommendWithOptions(OkrOpenRecommendRequest request, OkrOpenRecommendHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CandidateOkrItems))
            {
                body["candidateOkrItems"] = request.CandidateOkrItems;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.DeptIds))
            {
                body["deptIds"] = request.DeptIds;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.IsvAppId))
            {
                body["isvAppId"] = request.IsvAppId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UserId))
            {
                body["userId"] = request.UserId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Words))
            {
                body["words"] = request.Words;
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
                Action = "OkrOpenRecommend",
                Version = "algo_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/algo/okrs/recommend",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<OkrOpenRecommendResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>Okr内容推荐</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// OkrOpenRecommendRequest
        /// </param>
        /// <param name="headers">
        /// OkrOpenRecommendHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// OkrOpenRecommendResponse
        /// </returns>
        public async Task<OkrOpenRecommendResponse> OkrOpenRecommendWithOptionsAsync(OkrOpenRecommendRequest request, OkrOpenRecommendHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CandidateOkrItems))
            {
                body["candidateOkrItems"] = request.CandidateOkrItems;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.DeptIds))
            {
                body["deptIds"] = request.DeptIds;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.IsvAppId))
            {
                body["isvAppId"] = request.IsvAppId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UserId))
            {
                body["userId"] = request.UserId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Words))
            {
                body["words"] = request.Words;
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
                Action = "OkrOpenRecommend",
                Version = "algo_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/algo/okrs/recommend",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<OkrOpenRecommendResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>Okr内容推荐</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// OkrOpenRecommendRequest
        /// </param>
        /// 
        /// <returns>
        /// OkrOpenRecommendResponse
        /// </returns>
        public OkrOpenRecommendResponse OkrOpenRecommend(OkrOpenRecommendRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            OkrOpenRecommendHeaders headers = new OkrOpenRecommendHeaders();
            return OkrOpenRecommendWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>Okr内容推荐</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// OkrOpenRecommendRequest
        /// </param>
        /// 
        /// <returns>
        /// OkrOpenRecommendResponse
        /// </returns>
        public async Task<OkrOpenRecommendResponse> OkrOpenRecommendAsync(OkrOpenRecommendRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            OkrOpenRecommendHeaders headers = new OkrOpenRecommendHeaders();
            return await OkrOpenRecommendWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>魏桥铝原料预测任务查询</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// WeiqiaoAluminumQueryRequest
        /// </param>
        /// <param name="headers">
        /// WeiqiaoAluminumQueryHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// WeiqiaoAluminumQueryResponse
        /// </returns>
        public WeiqiaoAluminumQueryResponse WeiqiaoAluminumQueryWithOptions(WeiqiaoAluminumQueryRequest request, WeiqiaoAluminumQueryHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.TaskId))
            {
                body["task_id"] = request.TaskId;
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
                Action = "WeiqiaoAluminumQuery",
                Version = "algo_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/algo/industry/weiqiao/aluminum/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<WeiqiaoAluminumQueryResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>魏桥铝原料预测任务查询</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// WeiqiaoAluminumQueryRequest
        /// </param>
        /// <param name="headers">
        /// WeiqiaoAluminumQueryHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// WeiqiaoAluminumQueryResponse
        /// </returns>
        public async Task<WeiqiaoAluminumQueryResponse> WeiqiaoAluminumQueryWithOptionsAsync(WeiqiaoAluminumQueryRequest request, WeiqiaoAluminumQueryHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.TaskId))
            {
                body["task_id"] = request.TaskId;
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
                Action = "WeiqiaoAluminumQuery",
                Version = "algo_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/algo/industry/weiqiao/aluminum/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<WeiqiaoAluminumQueryResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>魏桥铝原料预测任务查询</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// WeiqiaoAluminumQueryRequest
        /// </param>
        /// 
        /// <returns>
        /// WeiqiaoAluminumQueryResponse
        /// </returns>
        public WeiqiaoAluminumQueryResponse WeiqiaoAluminumQuery(WeiqiaoAluminumQueryRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            WeiqiaoAluminumQueryHeaders headers = new WeiqiaoAluminumQueryHeaders();
            return WeiqiaoAluminumQueryWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>魏桥铝原料预测任务查询</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// WeiqiaoAluminumQueryRequest
        /// </param>
        /// 
        /// <returns>
        /// WeiqiaoAluminumQueryResponse
        /// </returns>
        public async Task<WeiqiaoAluminumQueryResponse> WeiqiaoAluminumQueryAsync(WeiqiaoAluminumQueryRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            WeiqiaoAluminumQueryHeaders headers = new WeiqiaoAluminumQueryHeaders();
            return await WeiqiaoAluminumQueryWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>魏桥铝原料预测任务提交</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// WeiqiaoAluminumSubmitRequest
        /// </param>
        /// <param name="headers">
        /// WeiqiaoAluminumSubmitHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// WeiqiaoAluminumSubmitResponse
        /// </returns>
        public WeiqiaoAluminumSubmitResponse WeiqiaoAluminumSubmitWithOptions(WeiqiaoAluminumSubmitRequest request, WeiqiaoAluminumSubmitHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CurrentFurnace))
            {
                body["current_furnace"] = request.CurrentFurnace;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.DilutionConfig))
            {
                body["dilution_config"] = request.DilutionConfig;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.HistoryFurnace))
            {
                body["history_furnace"] = request.HistoryFurnace;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RawMaterials))
            {
                body["raw_materials"] = request.RawMaterials;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Target))
            {
                body["target"] = request.Target;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.TargetRanges))
            {
                body["target_ranges"] = request.TargetRanges;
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
                Action = "WeiqiaoAluminumSubmit",
                Version = "algo_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/algo/industry/weiqiao/aluminum/submit",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<WeiqiaoAluminumSubmitResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>魏桥铝原料预测任务提交</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// WeiqiaoAluminumSubmitRequest
        /// </param>
        /// <param name="headers">
        /// WeiqiaoAluminumSubmitHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// WeiqiaoAluminumSubmitResponse
        /// </returns>
        public async Task<WeiqiaoAluminumSubmitResponse> WeiqiaoAluminumSubmitWithOptionsAsync(WeiqiaoAluminumSubmitRequest request, WeiqiaoAluminumSubmitHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CurrentFurnace))
            {
                body["current_furnace"] = request.CurrentFurnace;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.DilutionConfig))
            {
                body["dilution_config"] = request.DilutionConfig;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.HistoryFurnace))
            {
                body["history_furnace"] = request.HistoryFurnace;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RawMaterials))
            {
                body["raw_materials"] = request.RawMaterials;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Target))
            {
                body["target"] = request.Target;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.TargetRanges))
            {
                body["target_ranges"] = request.TargetRanges;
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
                Action = "WeiqiaoAluminumSubmit",
                Version = "algo_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/algo/industry/weiqiao/aluminum/submit",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<WeiqiaoAluminumSubmitResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>魏桥铝原料预测任务提交</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// WeiqiaoAluminumSubmitRequest
        /// </param>
        /// 
        /// <returns>
        /// WeiqiaoAluminumSubmitResponse
        /// </returns>
        public WeiqiaoAluminumSubmitResponse WeiqiaoAluminumSubmit(WeiqiaoAluminumSubmitRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            WeiqiaoAluminumSubmitHeaders headers = new WeiqiaoAluminumSubmitHeaders();
            return WeiqiaoAluminumSubmitWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>魏桥铝原料预测任务提交</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// WeiqiaoAluminumSubmitRequest
        /// </param>
        /// 
        /// <returns>
        /// WeiqiaoAluminumSubmitResponse
        /// </returns>
        public async Task<WeiqiaoAluminumSubmitResponse> WeiqiaoAluminumSubmitAsync(WeiqiaoAluminumSubmitRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            WeiqiaoAluminumSubmitHeaders headers = new WeiqiaoAluminumSubmitHeaders();
            return await WeiqiaoAluminumSubmitWithOptionsAsync(request, headers, runtime);
        }

    }
}
