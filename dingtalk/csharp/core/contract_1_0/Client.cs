// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections;
using System.Collections.Generic;
using System.IO;
using System.Threading.Tasks;

using Tea;
using Tea.Utils;

using AlibabaCloud.SDK.Dingtalkcontract_1_0.Models;

namespace AlibabaCloud.SDK.Dingtalkcontract_1_0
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
        /// <para>相对方交易风险分析</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// AnalyzeSubjectTransactionRiskRequest
        /// </param>
        /// <param name="headers">
        /// AnalyzeSubjectTransactionRiskHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// AnalyzeSubjectTransactionRiskResponse
        /// </returns>
        public AnalyzeSubjectTransactionRiskResponse AnalyzeSubjectTransactionRiskWithOptions(AnalyzeSubjectTransactionRiskRequest request, AnalyzeSubjectTransactionRiskHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> query = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractId))
            {
                query["contractId"] = request.ContractId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                query["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.HistoryEndTime))
            {
                query["historyEndTime"] = request.HistoryEndTime;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.HistoryStartTime))
            {
                query["historyStartTime"] = request.HistoryStartTime;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.StaffId))
            {
                query["staffId"] = request.StaffId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SubjectUniqueCode))
            {
                query["subjectUniqueCode"] = request.SubjectUniqueCode;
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
                Action = "AnalyzeSubjectTransactionRisk",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/subjects/transaction-risks/analyze",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<AnalyzeSubjectTransactionRiskResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>相对方交易风险分析</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// AnalyzeSubjectTransactionRiskRequest
        /// </param>
        /// <param name="headers">
        /// AnalyzeSubjectTransactionRiskHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// AnalyzeSubjectTransactionRiskResponse
        /// </returns>
        public async Task<AnalyzeSubjectTransactionRiskResponse> AnalyzeSubjectTransactionRiskWithOptionsAsync(AnalyzeSubjectTransactionRiskRequest request, AnalyzeSubjectTransactionRiskHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> query = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractId))
            {
                query["contractId"] = request.ContractId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                query["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.HistoryEndTime))
            {
                query["historyEndTime"] = request.HistoryEndTime;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.HistoryStartTime))
            {
                query["historyStartTime"] = request.HistoryStartTime;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.StaffId))
            {
                query["staffId"] = request.StaffId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SubjectUniqueCode))
            {
                query["subjectUniqueCode"] = request.SubjectUniqueCode;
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
                Action = "AnalyzeSubjectTransactionRisk",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/subjects/transaction-risks/analyze",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<AnalyzeSubjectTransactionRiskResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>相对方交易风险分析</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// AnalyzeSubjectTransactionRiskRequest
        /// </param>
        /// 
        /// <returns>
        /// AnalyzeSubjectTransactionRiskResponse
        /// </returns>
        public AnalyzeSubjectTransactionRiskResponse AnalyzeSubjectTransactionRisk(AnalyzeSubjectTransactionRiskRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            AnalyzeSubjectTransactionRiskHeaders headers = new AnalyzeSubjectTransactionRiskHeaders();
            return AnalyzeSubjectTransactionRiskWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>相对方交易风险分析</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// AnalyzeSubjectTransactionRiskRequest
        /// </param>
        /// 
        /// <returns>
        /// AnalyzeSubjectTransactionRiskResponse
        /// </returns>
        public async Task<AnalyzeSubjectTransactionRiskResponse> AnalyzeSubjectTransactionRiskAsync(AnalyzeSubjectTransactionRiskRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            AnalyzeSubjectTransactionRiskHeaders headers = new AnalyzeSubjectTransactionRiskHeaders();
            return await AnalyzeSubjectTransactionRiskWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>异步发起合同解析</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// AsyncCreateContractAnalysisRequest
        /// </param>
        /// <param name="headers">
        /// AsyncCreateContractAnalysisHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// AsyncCreateContractAnalysisResponse
        /// </returns>
        public AsyncCreateContractAnalysisResponse AsyncCreateContractAnalysisWithOptions(AsyncCreateContractAnalysisRequest request, AsyncCreateContractAnalysisHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileInfo))
            {
                body["fileInfo"] = request.FileInfo;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.OriginatorUserId))
            {
                body["originatorUserId"] = request.OriginatorUserId;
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
                Action = "AsyncCreateContractAnalysis",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/review/asyncCreateContractAnalysis",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<AsyncCreateContractAnalysisResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>异步发起合同解析</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// AsyncCreateContractAnalysisRequest
        /// </param>
        /// <param name="headers">
        /// AsyncCreateContractAnalysisHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// AsyncCreateContractAnalysisResponse
        /// </returns>
        public async Task<AsyncCreateContractAnalysisResponse> AsyncCreateContractAnalysisWithOptionsAsync(AsyncCreateContractAnalysisRequest request, AsyncCreateContractAnalysisHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileInfo))
            {
                body["fileInfo"] = request.FileInfo;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.OriginatorUserId))
            {
                body["originatorUserId"] = request.OriginatorUserId;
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
                Action = "AsyncCreateContractAnalysis",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/review/asyncCreateContractAnalysis",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<AsyncCreateContractAnalysisResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>异步发起合同解析</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// AsyncCreateContractAnalysisRequest
        /// </param>
        /// 
        /// <returns>
        /// AsyncCreateContractAnalysisResponse
        /// </returns>
        public AsyncCreateContractAnalysisResponse AsyncCreateContractAnalysis(AsyncCreateContractAnalysisRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            AsyncCreateContractAnalysisHeaders headers = new AsyncCreateContractAnalysisHeaders();
            return AsyncCreateContractAnalysisWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>异步发起合同解析</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// AsyncCreateContractAnalysisRequest
        /// </param>
        /// 
        /// <returns>
        /// AsyncCreateContractAnalysisResponse
        /// </returns>
        public async Task<AsyncCreateContractAnalysisResponse> AsyncCreateContractAnalysisAsync(AsyncCreateContractAnalysisRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            AsyncCreateContractAnalysisHeaders headers = new AsyncCreateContractAnalysisHeaders();
            return await AsyncCreateContractAnalysisWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>智能法务取消合同审查</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CancelContractReviewRequest
        /// </param>
        /// <param name="headers">
        /// CancelContractReviewHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CancelContractReviewResponse
        /// </returns>
        public CancelContractReviewResponse CancelContractReviewWithOptions(CancelContractReviewRequest request, CancelContractReviewHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewType))
            {
                body["reviewType"] = request.ReviewType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.TaskId))
            {
                body["taskId"] = request.TaskId;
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
                Action = "CancelContractReview",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/review/cancel",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CancelContractReviewResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>智能法务取消合同审查</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CancelContractReviewRequest
        /// </param>
        /// <param name="headers">
        /// CancelContractReviewHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CancelContractReviewResponse
        /// </returns>
        public async Task<CancelContractReviewResponse> CancelContractReviewWithOptionsAsync(CancelContractReviewRequest request, CancelContractReviewHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewType))
            {
                body["reviewType"] = request.ReviewType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.TaskId))
            {
                body["taskId"] = request.TaskId;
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
                Action = "CancelContractReview",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/review/cancel",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CancelContractReviewResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>智能法务取消合同审查</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CancelContractReviewRequest
        /// </param>
        /// 
        /// <returns>
        /// CancelContractReviewResponse
        /// </returns>
        public CancelContractReviewResponse CancelContractReview(CancelContractReviewRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CancelContractReviewHeaders headers = new CancelContractReviewHeaders();
            return CancelContractReviewWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>智能法务取消合同审查</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CancelContractReviewRequest
        /// </param>
        /// 
        /// <returns>
        /// CancelContractReviewResponse
        /// </returns>
        public async Task<CancelContractReviewResponse> CancelContractReviewAsync(CancelContractReviewRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CancelContractReviewHeaders headers = new CancelContractReviewHeaders();
            return await CancelContractReviewWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>取消审查工单接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CancelReviewOrderRequest
        /// </param>
        /// <param name="headers">
        /// CancelReviewOrderHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CancelReviewOrderResponse
        /// </returns>
        public CancelReviewOrderResponse CancelReviewOrderWithOptions(CancelReviewOrderRequest request, CancelReviewOrderHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.EndFiles))
            {
                body["endFiles"] = request.EndFiles;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Extension))
            {
                body["extension"] = request.Extension;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.OrderId))
            {
                body["orderId"] = request.OrderId;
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
                Action = "CancelReviewOrder",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/reviews/cancel",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CancelReviewOrderResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>取消审查工单接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CancelReviewOrderRequest
        /// </param>
        /// <param name="headers">
        /// CancelReviewOrderHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CancelReviewOrderResponse
        /// </returns>
        public async Task<CancelReviewOrderResponse> CancelReviewOrderWithOptionsAsync(CancelReviewOrderRequest request, CancelReviewOrderHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.EndFiles))
            {
                body["endFiles"] = request.EndFiles;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Extension))
            {
                body["extension"] = request.Extension;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.OrderId))
            {
                body["orderId"] = request.OrderId;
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
                Action = "CancelReviewOrder",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/reviews/cancel",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CancelReviewOrderResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>取消审查工单接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CancelReviewOrderRequest
        /// </param>
        /// 
        /// <returns>
        /// CancelReviewOrderResponse
        /// </returns>
        public CancelReviewOrderResponse CancelReviewOrder(CancelReviewOrderRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CancelReviewOrderHeaders headers = new CancelReviewOrderHeaders();
            return CancelReviewOrderWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>取消审查工单接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CancelReviewOrderRequest
        /// </param>
        /// 
        /// <returns>
        /// CancelReviewOrderResponse
        /// </returns>
        public async Task<CancelReviewOrderResponse> CancelReviewOrderAsync(CancelReviewOrderRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CancelReviewOrderHeaders headers = new CancelReviewOrderHeaders();
            return await CancelReviewOrderWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询esign文件是否正常</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CheckEsignFileRequest
        /// </param>
        /// <param name="headers">
        /// CheckEsignFileHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CheckEsignFileResponse
        /// </returns>
        public CheckEsignFileResponse CheckEsignFileWithOptions(CheckEsignFileRequest request, CheckEsignFileHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileId))
            {
                body["fileId"] = request.FileId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SpaceId))
            {
                body["spaceId"] = request.SpaceId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UserId))
            {
                body["userId"] = request.UserId;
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
                Action = "CheckEsignFile",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/esignFiles/check",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CheckEsignFileResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询esign文件是否正常</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CheckEsignFileRequest
        /// </param>
        /// <param name="headers">
        /// CheckEsignFileHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CheckEsignFileResponse
        /// </returns>
        public async Task<CheckEsignFileResponse> CheckEsignFileWithOptionsAsync(CheckEsignFileRequest request, CheckEsignFileHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileId))
            {
                body["fileId"] = request.FileId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SpaceId))
            {
                body["spaceId"] = request.SpaceId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UserId))
            {
                body["userId"] = request.UserId;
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
                Action = "CheckEsignFile",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/esignFiles/check",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CheckEsignFileResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询esign文件是否正常</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CheckEsignFileRequest
        /// </param>
        /// 
        /// <returns>
        /// CheckEsignFileResponse
        /// </returns>
        public CheckEsignFileResponse CheckEsignFile(CheckEsignFileRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CheckEsignFileHeaders headers = new CheckEsignFileHeaders();
            return CheckEsignFileWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询esign文件是否正常</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CheckEsignFileRequest
        /// </param>
        /// 
        /// <returns>
        /// CheckEsignFileResponse
        /// </returns>
        public async Task<CheckEsignFileResponse> CheckEsignFileAsync(CheckEsignFileRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CheckEsignFileHeaders headers = new CheckEsignFileHeaders();
            return await CheckEsignFileWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>确认发起合同审查</para>
        /// </summary>
        /// 
        /// <param name="tmpReq">
        /// ConfirmContractReviewRequest
        /// </param>
        /// <param name="headers">
        /// ConfirmContractReviewHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// ConfirmContractReviewResponse
        /// </returns>
        public ConfirmContractReviewResponse ConfirmContractReviewWithOptions(ConfirmContractReviewRequest tmpReq, ConfirmContractReviewHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(tmpReq);
            ConfirmContractReviewShrinkRequest request = new ConfirmContractReviewShrinkRequest();
            AlibabaCloud.OpenApiUtil.Client.Convert(tmpReq, request);
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(tmpReq.CustomRules))
            {
                request.CustomRulesShrink = AlibabaCloud.OpenApiUtil.Client.ArrayToStringWithSpecifiedStyle(tmpReq.CustomRules, "custom_rules", "json");
            }
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Action))
            {
                body["action"] = request.Action;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ChecklistId))
            {
                body["checklist_id"] = request.ChecklistId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractType))
            {
                body["contract_type"] = request.ContractType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CustomRulesShrink))
            {
                body["custom_rules"] = request.CustomRulesShrink;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewId))
            {
                body["review_id"] = request.ReviewId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Scale))
            {
                body["scale"] = request.Scale;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SessionId))
            {
                body["session_id"] = request.SessionId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Standpoint))
            {
                body["standpoint"] = request.Standpoint;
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
                Action = "ConfirmContractReview",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/api/review/confirm",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<ConfirmContractReviewResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>确认发起合同审查</para>
        /// </summary>
        /// 
        /// <param name="tmpReq">
        /// ConfirmContractReviewRequest
        /// </param>
        /// <param name="headers">
        /// ConfirmContractReviewHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// ConfirmContractReviewResponse
        /// </returns>
        public async Task<ConfirmContractReviewResponse> ConfirmContractReviewWithOptionsAsync(ConfirmContractReviewRequest tmpReq, ConfirmContractReviewHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(tmpReq);
            ConfirmContractReviewShrinkRequest request = new ConfirmContractReviewShrinkRequest();
            AlibabaCloud.OpenApiUtil.Client.Convert(tmpReq, request);
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(tmpReq.CustomRules))
            {
                request.CustomRulesShrink = AlibabaCloud.OpenApiUtil.Client.ArrayToStringWithSpecifiedStyle(tmpReq.CustomRules, "custom_rules", "json");
            }
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Action))
            {
                body["action"] = request.Action;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ChecklistId))
            {
                body["checklist_id"] = request.ChecklistId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractType))
            {
                body["contract_type"] = request.ContractType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CustomRulesShrink))
            {
                body["custom_rules"] = request.CustomRulesShrink;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewId))
            {
                body["review_id"] = request.ReviewId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Scale))
            {
                body["scale"] = request.Scale;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SessionId))
            {
                body["session_id"] = request.SessionId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Standpoint))
            {
                body["standpoint"] = request.Standpoint;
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
                Action = "ConfirmContractReview",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/api/review/confirm",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<ConfirmContractReviewResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>确认发起合同审查</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// ConfirmContractReviewRequest
        /// </param>
        /// 
        /// <returns>
        /// ConfirmContractReviewResponse
        /// </returns>
        public ConfirmContractReviewResponse ConfirmContractReview(ConfirmContractReviewRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            ConfirmContractReviewHeaders headers = new ConfirmContractReviewHeaders();
            return ConfirmContractReviewWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>确认发起合同审查</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// ConfirmContractReviewRequest
        /// </param>
        /// 
        /// <returns>
        /// ConfirmContractReviewResponse
        /// </returns>
        public async Task<ConfirmContractReviewResponse> ConfirmContractReviewAsync(ConfirmContractReviewRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            ConfirmContractReviewHeaders headers = new ConfirmContractReviewHeaders();
            return await ConfirmContractReviewWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>ai合同审查结果回调</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// ContractAiReviewResultNotifyRequest
        /// </param>
        /// <param name="headers">
        /// ContractAiReviewResultNotifyHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// ContractAiReviewResultNotifyResponse
        /// </returns>
        public ContractAiReviewResultNotifyResponse ContractAiReviewResultNotifyWithOptions(ContractAiReviewResultNotifyRequest request, ContractAiReviewResultNotifyHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Annotations))
            {
                body["annotations"] = request.Annotations;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractAiReviewCorpId))
            {
                body["contractAiReviewCorpId"] = request.ContractAiReviewCorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractAiReviewId))
            {
                body["contractAiReviewId"] = request.ContractAiReviewId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ErrorCode))
            {
                body["errorCode"] = request.ErrorCode;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ErrorMsg))
            {
                body["errorMsg"] = request.ErrorMsg;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Extension))
            {
                body["extension"] = request.Extension;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Success))
            {
                body["success"] = request.Success;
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
                Action = "ContractAiReviewResultNotify",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/aiReviews/results/notify",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<ContractAiReviewResultNotifyResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>ai合同审查结果回调</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// ContractAiReviewResultNotifyRequest
        /// </param>
        /// <param name="headers">
        /// ContractAiReviewResultNotifyHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// ContractAiReviewResultNotifyResponse
        /// </returns>
        public async Task<ContractAiReviewResultNotifyResponse> ContractAiReviewResultNotifyWithOptionsAsync(ContractAiReviewResultNotifyRequest request, ContractAiReviewResultNotifyHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Annotations))
            {
                body["annotations"] = request.Annotations;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractAiReviewCorpId))
            {
                body["contractAiReviewCorpId"] = request.ContractAiReviewCorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractAiReviewId))
            {
                body["contractAiReviewId"] = request.ContractAiReviewId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ErrorCode))
            {
                body["errorCode"] = request.ErrorCode;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ErrorMsg))
            {
                body["errorMsg"] = request.ErrorMsg;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Extension))
            {
                body["extension"] = request.Extension;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Success))
            {
                body["success"] = request.Success;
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
                Action = "ContractAiReviewResultNotify",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/aiReviews/results/notify",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<ContractAiReviewResultNotifyResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>ai合同审查结果回调</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// ContractAiReviewResultNotifyRequest
        /// </param>
        /// 
        /// <returns>
        /// ContractAiReviewResultNotifyResponse
        /// </returns>
        public ContractAiReviewResultNotifyResponse ContractAiReviewResultNotify(ContractAiReviewResultNotifyRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            ContractAiReviewResultNotifyHeaders headers = new ContractAiReviewResultNotifyHeaders();
            return ContractAiReviewResultNotifyWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>ai合同审查结果回调</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// ContractAiReviewResultNotifyRequest
        /// </param>
        /// 
        /// <returns>
        /// ContractAiReviewResultNotifyResponse
        /// </returns>
        public async Task<ContractAiReviewResultNotifyResponse> ContractAiReviewResultNotifyAsync(ContractAiReviewResultNotifyRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            ContractAiReviewResultNotifyHeaders headers = new ContractAiReviewResultNotifyHeaders();
            return await ContractAiReviewResultNotifyWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>合同权益核销</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// ContractBenefitConsumeRequest
        /// </param>
        /// <param name="headers">
        /// ContractBenefitConsumeHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// ContractBenefitConsumeResponse
        /// </returns>
        public ContractBenefitConsumeResponse ContractBenefitConsumeWithOptions(ContractBenefitConsumeRequest request, ContractBenefitConsumeHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.BenefitPoint))
            {
                body["benefitPoint"] = request.BenefitPoint;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.BizRequestId))
            {
                body["bizRequestId"] = request.BizRequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ConsumeQuota))
            {
                body["consumeQuota"] = request.ConsumeQuota;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ExtParams))
            {
                body["extParams"] = request.ExtParams;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.IsvCorpId))
            {
                body["isvCorpId"] = request.IsvCorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.OptUnionId))
            {
                body["optUnionId"] = request.OptUnionId;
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
                Action = "ContractBenefitConsume",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/benefits/consume",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<ContractBenefitConsumeResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>合同权益核销</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// ContractBenefitConsumeRequest
        /// </param>
        /// <param name="headers">
        /// ContractBenefitConsumeHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// ContractBenefitConsumeResponse
        /// </returns>
        public async Task<ContractBenefitConsumeResponse> ContractBenefitConsumeWithOptionsAsync(ContractBenefitConsumeRequest request, ContractBenefitConsumeHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.BenefitPoint))
            {
                body["benefitPoint"] = request.BenefitPoint;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.BizRequestId))
            {
                body["bizRequestId"] = request.BizRequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ConsumeQuota))
            {
                body["consumeQuota"] = request.ConsumeQuota;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ExtParams))
            {
                body["extParams"] = request.ExtParams;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.IsvCorpId))
            {
                body["isvCorpId"] = request.IsvCorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.OptUnionId))
            {
                body["optUnionId"] = request.OptUnionId;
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
                Action = "ContractBenefitConsume",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/benefits/consume",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<ContractBenefitConsumeResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>合同权益核销</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// ContractBenefitConsumeRequest
        /// </param>
        /// 
        /// <returns>
        /// ContractBenefitConsumeResponse
        /// </returns>
        public ContractBenefitConsumeResponse ContractBenefitConsume(ContractBenefitConsumeRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            ContractBenefitConsumeHeaders headers = new ContractBenefitConsumeHeaders();
            return ContractBenefitConsumeWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>合同权益核销</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// ContractBenefitConsumeRequest
        /// </param>
        /// 
        /// <returns>
        /// ContractBenefitConsumeResponse
        /// </returns>
        public async Task<ContractBenefitConsumeResponse> ContractBenefitConsumeAsync(ContractBenefitConsumeRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            ContractBenefitConsumeHeaders headers = new ContractBenefitConsumeHeaders();
            return await ContractBenefitConsumeWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>在审查清单里创建自定义规则</para>
        /// </summary>
        /// 
        /// <param name="tmpReq">
        /// CreateChecklistRuleRequest
        /// </param>
        /// <param name="headers">
        /// CreateChecklistRuleHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateChecklistRuleResponse
        /// </returns>
        public CreateChecklistRuleResponse CreateChecklistRuleWithOptions(string checklistId, CreateChecklistRuleRequest tmpReq, CreateChecklistRuleHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(tmpReq);
            CreateChecklistRuleShrinkRequest request = new CreateChecklistRuleShrinkRequest();
            AlibabaCloud.OpenApiUtil.Client.Convert(tmpReq, request);
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(tmpReq.Items))
            {
                request.ItemsShrink = AlibabaCloud.OpenApiUtil.Client.ArrayToStringWithSpecifiedStyle(tmpReq.Items, "items", "json");
            }
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractType))
            {
                body["contract_type"] = request.ContractType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corp_id"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Description))
            {
                body["description"] = request.Description;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ItemsShrink))
            {
                body["items"] = request.ItemsShrink;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Name))
            {
                body["name"] = request.Name;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RiskLevel))
            {
                body["risk_level"] = request.RiskLevel;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Standpoint))
            {
                body["standpoint"] = request.Standpoint;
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
                Action = "CreateChecklistRule",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/api/review-rules/checklists/" + checklistId + "/rules",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateChecklistRuleResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>在审查清单里创建自定义规则</para>
        /// </summary>
        /// 
        /// <param name="tmpReq">
        /// CreateChecklistRuleRequest
        /// </param>
        /// <param name="headers">
        /// CreateChecklistRuleHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateChecklistRuleResponse
        /// </returns>
        public async Task<CreateChecklistRuleResponse> CreateChecklistRuleWithOptionsAsync(string checklistId, CreateChecklistRuleRequest tmpReq, CreateChecklistRuleHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(tmpReq);
            CreateChecklistRuleShrinkRequest request = new CreateChecklistRuleShrinkRequest();
            AlibabaCloud.OpenApiUtil.Client.Convert(tmpReq, request);
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(tmpReq.Items))
            {
                request.ItemsShrink = AlibabaCloud.OpenApiUtil.Client.ArrayToStringWithSpecifiedStyle(tmpReq.Items, "items", "json");
            }
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractType))
            {
                body["contract_type"] = request.ContractType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corp_id"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Description))
            {
                body["description"] = request.Description;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ItemsShrink))
            {
                body["items"] = request.ItemsShrink;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Name))
            {
                body["name"] = request.Name;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RiskLevel))
            {
                body["risk_level"] = request.RiskLevel;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Standpoint))
            {
                body["standpoint"] = request.Standpoint;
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
                Action = "CreateChecklistRule",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/api/review-rules/checklists/" + checklistId + "/rules",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateChecklistRuleResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>在审查清单里创建自定义规则</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateChecklistRuleRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateChecklistRuleResponse
        /// </returns>
        public CreateChecklistRuleResponse CreateChecklistRule(string checklistId, CreateChecklistRuleRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateChecklistRuleHeaders headers = new CreateChecklistRuleHeaders();
            return CreateChecklistRuleWithOptions(checklistId, request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>在审查清单里创建自定义规则</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateChecklistRuleRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateChecklistRuleResponse
        /// </returns>
        public async Task<CreateChecklistRuleResponse> CreateChecklistRuleAsync(string checklistId, CreateChecklistRuleRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateChecklistRuleHeaders headers = new CreateChecklistRuleHeaders();
            return await CreateChecklistRuleWithOptionsAsync(checklistId, request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同比对任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractAppsCompareTaskRequest
        /// </param>
        /// <param name="headers">
        /// CreateContractAppsCompareTaskHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateContractAppsCompareTaskResponse
        /// </returns>
        public CreateContractAppsCompareTaskResponse CreateContractAppsCompareTaskWithOptions(CreateContractAppsCompareTaskRequest request, CreateContractAppsCompareTaskHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ComparativeFile))
            {
                body["comparativeFile"] = request.ComparativeFile;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ComparativeFileDownloadUrl))
            {
                body["comparativeFileDownloadUrl"] = request.ComparativeFileDownloadUrl;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ComparativeFileName))
            {
                body["comparativeFileName"] = request.ComparativeFileName;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileSource))
            {
                body["fileSource"] = request.FileSource;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.StandardFile))
            {
                body["standardFile"] = request.StandardFile;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.StandardFileDownloadUrl))
            {
                body["standardFileDownloadUrl"] = request.StandardFileDownloadUrl;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.StandardFileName))
            {
                body["standardFileName"] = request.StandardFileName;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "CreateContractAppsCompareTask",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/apps/comparisonTasks",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateContractAppsCompareTaskResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同比对任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractAppsCompareTaskRequest
        /// </param>
        /// <param name="headers">
        /// CreateContractAppsCompareTaskHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateContractAppsCompareTaskResponse
        /// </returns>
        public async Task<CreateContractAppsCompareTaskResponse> CreateContractAppsCompareTaskWithOptionsAsync(CreateContractAppsCompareTaskRequest request, CreateContractAppsCompareTaskHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ComparativeFile))
            {
                body["comparativeFile"] = request.ComparativeFile;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ComparativeFileDownloadUrl))
            {
                body["comparativeFileDownloadUrl"] = request.ComparativeFileDownloadUrl;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ComparativeFileName))
            {
                body["comparativeFileName"] = request.ComparativeFileName;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileSource))
            {
                body["fileSource"] = request.FileSource;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.StandardFile))
            {
                body["standardFile"] = request.StandardFile;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.StandardFileDownloadUrl))
            {
                body["standardFileDownloadUrl"] = request.StandardFileDownloadUrl;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.StandardFileName))
            {
                body["standardFileName"] = request.StandardFileName;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "CreateContractAppsCompareTask",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/apps/comparisonTasks",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateContractAppsCompareTaskResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同比对任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractAppsCompareTaskRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateContractAppsCompareTaskResponse
        /// </returns>
        public CreateContractAppsCompareTaskResponse CreateContractAppsCompareTask(CreateContractAppsCompareTaskRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateContractAppsCompareTaskHeaders headers = new CreateContractAppsCompareTaskHeaders();
            return CreateContractAppsCompareTaskWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同比对任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractAppsCompareTaskRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateContractAppsCompareTaskResponse
        /// </returns>
        public async Task<CreateContractAppsCompareTaskResponse> CreateContractAppsCompareTaskAsync(CreateContractAppsCompareTaskRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateContractAppsCompareTaskHeaders headers = new CreateContractAppsCompareTaskHeaders();
            return await CreateContractAppsCompareTaskWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同提取任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractAppsExtractTaskRequest
        /// </param>
        /// <param name="headers">
        /// CreateContractAppsExtractTaskHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateContractAppsExtractTaskResponse
        /// </returns>
        public CreateContractAppsExtractTaskResponse CreateContractAppsExtractTaskWithOptions(CreateContractAppsExtractTaskRequest request, CreateContractAppsExtractTaskHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFile))
            {
                body["contractFile"] = request.ContractFile;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFileDownloadUrl))
            {
                body["contractFileDownloadUrl"] = request.ContractFileDownloadUrl;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFileName))
            {
                body["contractFileName"] = request.ContractFileName;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ExtractKeys))
            {
                body["extractKeys"] = request.ExtractKeys;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileSource))
            {
                body["fileSource"] = request.FileSource;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "CreateContractAppsExtractTask",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/apps/extractTasks",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateContractAppsExtractTaskResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同提取任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractAppsExtractTaskRequest
        /// </param>
        /// <param name="headers">
        /// CreateContractAppsExtractTaskHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateContractAppsExtractTaskResponse
        /// </returns>
        public async Task<CreateContractAppsExtractTaskResponse> CreateContractAppsExtractTaskWithOptionsAsync(CreateContractAppsExtractTaskRequest request, CreateContractAppsExtractTaskHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFile))
            {
                body["contractFile"] = request.ContractFile;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFileDownloadUrl))
            {
                body["contractFileDownloadUrl"] = request.ContractFileDownloadUrl;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFileName))
            {
                body["contractFileName"] = request.ContractFileName;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ExtractKeys))
            {
                body["extractKeys"] = request.ExtractKeys;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileSource))
            {
                body["fileSource"] = request.FileSource;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "CreateContractAppsExtractTask",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/apps/extractTasks",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateContractAppsExtractTaskResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同提取任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractAppsExtractTaskRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateContractAppsExtractTaskResponse
        /// </returns>
        public CreateContractAppsExtractTaskResponse CreateContractAppsExtractTask(CreateContractAppsExtractTaskRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateContractAppsExtractTaskHeaders headers = new CreateContractAppsExtractTaskHeaders();
            return CreateContractAppsExtractTaskWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同提取任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractAppsExtractTaskRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateContractAppsExtractTaskResponse
        /// </returns>
        public async Task<CreateContractAppsExtractTaskResponse> CreateContractAppsExtractTaskAsync(CreateContractAppsExtractTaskRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateContractAppsExtractTaskHeaders headers = new CreateContractAppsExtractTaskHeaders();
            return await CreateContractAppsExtractTaskWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同审查任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractAppsReviewTaskRequest
        /// </param>
        /// <param name="headers">
        /// CreateContractAppsReviewTaskHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateContractAppsReviewTaskResponse
        /// </returns>
        public CreateContractAppsReviewTaskResponse CreateContractAppsReviewTaskWithOptions(CreateContractAppsReviewTaskRequest request, CreateContractAppsReviewTaskHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFile))
            {
                body["contractFile"] = request.ContractFile;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFileDownloadUrl))
            {
                body["contractFileDownloadUrl"] = request.ContractFileDownloadUrl;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFileName))
            {
                body["contractFileName"] = request.ContractFileName;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileSource))
            {
                body["fileSource"] = request.FileSource;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewCustomRules))
            {
                body["reviewCustomRules"] = request.ReviewCustomRules;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RuleType))
            {
                body["ruleType"] = request.RuleType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Standpoint))
            {
                body["standpoint"] = request.Standpoint;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "CreateContractAppsReviewTask",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/apps/reviewTasks",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateContractAppsReviewTaskResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同审查任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractAppsReviewTaskRequest
        /// </param>
        /// <param name="headers">
        /// CreateContractAppsReviewTaskHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateContractAppsReviewTaskResponse
        /// </returns>
        public async Task<CreateContractAppsReviewTaskResponse> CreateContractAppsReviewTaskWithOptionsAsync(CreateContractAppsReviewTaskRequest request, CreateContractAppsReviewTaskHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFile))
            {
                body["contractFile"] = request.ContractFile;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFileDownloadUrl))
            {
                body["contractFileDownloadUrl"] = request.ContractFileDownloadUrl;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFileName))
            {
                body["contractFileName"] = request.ContractFileName;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileSource))
            {
                body["fileSource"] = request.FileSource;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewCustomRules))
            {
                body["reviewCustomRules"] = request.ReviewCustomRules;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RuleType))
            {
                body["ruleType"] = request.RuleType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Standpoint))
            {
                body["standpoint"] = request.Standpoint;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "CreateContractAppsReviewTask",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/apps/reviewTasks",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateContractAppsReviewTaskResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同审查任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractAppsReviewTaskRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateContractAppsReviewTaskResponse
        /// </returns>
        public CreateContractAppsReviewTaskResponse CreateContractAppsReviewTask(CreateContractAppsReviewTaskRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateContractAppsReviewTaskHeaders headers = new CreateContractAppsReviewTaskHeaders();
            return CreateContractAppsReviewTaskWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同审查任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractAppsReviewTaskRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateContractAppsReviewTaskResponse
        /// </returns>
        public async Task<CreateContractAppsReviewTaskResponse> CreateContractAppsReviewTaskAsync(CreateContractAppsReviewTaskRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateContractAppsReviewTaskHeaders headers = new CreateContractAppsReviewTaskHeaders();
            return await CreateContractAppsReviewTaskWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同条款抽取任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractAppsTermsExtractEaskRequest
        /// </param>
        /// <param name="headers">
        /// CreateContractAppsTermsExtractEaskHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateContractAppsTermsExtractEaskResponse
        /// </returns>
        public CreateContractAppsTermsExtractEaskResponse CreateContractAppsTermsExtractEaskWithOptions(CreateContractAppsTermsExtractEaskRequest request, CreateContractAppsTermsExtractEaskHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFile))
            {
                body["contractFile"] = request.ContractFile;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFileDownloadUrl))
            {
                body["contractFileDownloadUrl"] = request.ContractFileDownloadUrl;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFileName))
            {
                body["contractFileName"] = request.ContractFileName;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ExtractRules))
            {
                body["extractRules"] = request.ExtractRules;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileSource))
            {
                body["fileSource"] = request.FileSource;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "CreateContractAppsTermsExtractEask",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/apps/termsExtractTasks",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateContractAppsTermsExtractEaskResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同条款抽取任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractAppsTermsExtractEaskRequest
        /// </param>
        /// <param name="headers">
        /// CreateContractAppsTermsExtractEaskHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateContractAppsTermsExtractEaskResponse
        /// </returns>
        public async Task<CreateContractAppsTermsExtractEaskResponse> CreateContractAppsTermsExtractEaskWithOptionsAsync(CreateContractAppsTermsExtractEaskRequest request, CreateContractAppsTermsExtractEaskHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFile))
            {
                body["contractFile"] = request.ContractFile;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFileDownloadUrl))
            {
                body["contractFileDownloadUrl"] = request.ContractFileDownloadUrl;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFileName))
            {
                body["contractFileName"] = request.ContractFileName;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ExtractRules))
            {
                body["extractRules"] = request.ExtractRules;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileSource))
            {
                body["fileSource"] = request.FileSource;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "CreateContractAppsTermsExtractEask",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/apps/termsExtractTasks",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateContractAppsTermsExtractEaskResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同条款抽取任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractAppsTermsExtractEaskRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateContractAppsTermsExtractEaskResponse
        /// </returns>
        public CreateContractAppsTermsExtractEaskResponse CreateContractAppsTermsExtractEask(CreateContractAppsTermsExtractEaskRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateContractAppsTermsExtractEaskHeaders headers = new CreateContractAppsTermsExtractEaskHeaders();
            return CreateContractAppsTermsExtractEaskWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同条款抽取任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractAppsTermsExtractEaskRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateContractAppsTermsExtractEaskResponse
        /// </returns>
        public async Task<CreateContractAppsTermsExtractEaskResponse> CreateContractAppsTermsExtractEaskAsync(CreateContractAppsTermsExtractEaskRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateContractAppsTermsExtractEaskHeaders headers = new CreateContractAppsTermsExtractEaskHeaders();
            return await CreateContractAppsTermsExtractEaskWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同比对任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractCompareTaskRequest
        /// </param>
        /// <param name="headers">
        /// CreateContractCompareTaskHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateContractCompareTaskResponse
        /// </returns>
        public CreateContractCompareTaskResponse CreateContractCompareTaskWithOptions(CreateContractCompareTaskRequest request, CreateContractCompareTaskHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ComparativeFile))
            {
                body["comparativeFile"] = request.ComparativeFile;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ComparativeFileDownloadUrl))
            {
                body["comparativeFileDownloadUrl"] = request.ComparativeFileDownloadUrl;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ComparativeFileName))
            {
                body["comparativeFileName"] = request.ComparativeFileName;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileSource))
            {
                body["fileSource"] = request.FileSource;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.StandardFile))
            {
                body["standardFile"] = request.StandardFile;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.StandardFileDownloadUrl))
            {
                body["standardFileDownloadUrl"] = request.StandardFileDownloadUrl;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.StandardFileName))
            {
                body["standardFileName"] = request.StandardFileName;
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
                Action = "CreateContractCompareTask",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/comparisonTasks",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateContractCompareTaskResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同比对任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractCompareTaskRequest
        /// </param>
        /// <param name="headers">
        /// CreateContractCompareTaskHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateContractCompareTaskResponse
        /// </returns>
        public async Task<CreateContractCompareTaskResponse> CreateContractCompareTaskWithOptionsAsync(CreateContractCompareTaskRequest request, CreateContractCompareTaskHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ComparativeFile))
            {
                body["comparativeFile"] = request.ComparativeFile;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ComparativeFileDownloadUrl))
            {
                body["comparativeFileDownloadUrl"] = request.ComparativeFileDownloadUrl;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ComparativeFileName))
            {
                body["comparativeFileName"] = request.ComparativeFileName;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileSource))
            {
                body["fileSource"] = request.FileSource;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.StandardFile))
            {
                body["standardFile"] = request.StandardFile;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.StandardFileDownloadUrl))
            {
                body["standardFileDownloadUrl"] = request.StandardFileDownloadUrl;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.StandardFileName))
            {
                body["standardFileName"] = request.StandardFileName;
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
                Action = "CreateContractCompareTask",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/comparisonTasks",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateContractCompareTaskResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同比对任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractCompareTaskRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateContractCompareTaskResponse
        /// </returns>
        public CreateContractCompareTaskResponse CreateContractCompareTask(CreateContractCompareTaskRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateContractCompareTaskHeaders headers = new CreateContractCompareTaskHeaders();
            return CreateContractCompareTaskWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同比对任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractCompareTaskRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateContractCompareTaskResponse
        /// </returns>
        public async Task<CreateContractCompareTaskResponse> CreateContractCompareTaskAsync(CreateContractCompareTaskRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateContractCompareTaskHeaders headers = new CreateContractCompareTaskHeaders();
            return await CreateContractCompareTaskWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同提取任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractExtractTaskRequest
        /// </param>
        /// <param name="headers">
        /// CreateContractExtractTaskHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateContractExtractTaskResponse
        /// </returns>
        public CreateContractExtractTaskResponse CreateContractExtractTaskWithOptions(CreateContractExtractTaskRequest request, CreateContractExtractTaskHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFile))
            {
                body["contractFile"] = request.ContractFile;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFileDownloadUrl))
            {
                body["contractFileDownloadUrl"] = request.ContractFileDownloadUrl;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFileName))
            {
                body["contractFileName"] = request.ContractFileName;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ExtractKeys))
            {
                body["extractKeys"] = request.ExtractKeys;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileSource))
            {
                body["fileSource"] = request.FileSource;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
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
                Action = "CreateContractExtractTask",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/extractTasks",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateContractExtractTaskResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同提取任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractExtractTaskRequest
        /// </param>
        /// <param name="headers">
        /// CreateContractExtractTaskHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateContractExtractTaskResponse
        /// </returns>
        public async Task<CreateContractExtractTaskResponse> CreateContractExtractTaskWithOptionsAsync(CreateContractExtractTaskRequest request, CreateContractExtractTaskHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFile))
            {
                body["contractFile"] = request.ContractFile;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFileDownloadUrl))
            {
                body["contractFileDownloadUrl"] = request.ContractFileDownloadUrl;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFileName))
            {
                body["contractFileName"] = request.ContractFileName;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ExtractKeys))
            {
                body["extractKeys"] = request.ExtractKeys;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileSource))
            {
                body["fileSource"] = request.FileSource;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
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
                Action = "CreateContractExtractTask",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/extractTasks",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateContractExtractTaskResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同提取任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractExtractTaskRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateContractExtractTaskResponse
        /// </returns>
        public CreateContractExtractTaskResponse CreateContractExtractTask(CreateContractExtractTaskRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateContractExtractTaskHeaders headers = new CreateContractExtractTaskHeaders();
            return CreateContractExtractTaskWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同提取任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractExtractTaskRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateContractExtractTaskResponse
        /// </returns>
        public async Task<CreateContractExtractTaskResponse> CreateContractExtractTaskAsync(CreateContractExtractTaskRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateContractExtractTaskHeaders headers = new CreateContractExtractTaskHeaders();
            return await CreateContractExtractTaskWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>智能法务发起合同审查</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractReviewRequest
        /// </param>
        /// <param name="headers">
        /// CreateContractReviewHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateContractReviewResponse
        /// </returns>
        public CreateContractReviewResponse CreateContractReviewWithOptions(CreateContractReviewRequest request, CreateContractReviewHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CompanyList))
            {
                body["companyList"] = request.CompanyList;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CustomReviewRules))
            {
                body["customReviewRules"] = request.CustomReviewRules;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileInfo))
            {
                body["fileInfo"] = request.FileInfo;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.OriginatorUserId))
            {
                body["originatorUserId"] = request.OriginatorUserId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewPosition))
            {
                body["reviewPosition"] = request.ReviewPosition;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewResultType))
            {
                body["reviewResultType"] = request.ReviewResultType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewType))
            {
                body["reviewType"] = request.ReviewType;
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
                Action = "CreateContractReview",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/review/create",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateContractReviewResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>智能法务发起合同审查</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractReviewRequest
        /// </param>
        /// <param name="headers">
        /// CreateContractReviewHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateContractReviewResponse
        /// </returns>
        public async Task<CreateContractReviewResponse> CreateContractReviewWithOptionsAsync(CreateContractReviewRequest request, CreateContractReviewHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CompanyList))
            {
                body["companyList"] = request.CompanyList;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CustomReviewRules))
            {
                body["customReviewRules"] = request.CustomReviewRules;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileInfo))
            {
                body["fileInfo"] = request.FileInfo;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.OriginatorUserId))
            {
                body["originatorUserId"] = request.OriginatorUserId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewPosition))
            {
                body["reviewPosition"] = request.ReviewPosition;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewResultType))
            {
                body["reviewResultType"] = request.ReviewResultType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewType))
            {
                body["reviewType"] = request.ReviewType;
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
                Action = "CreateContractReview",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/review/create",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateContractReviewResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>智能法务发起合同审查</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractReviewRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateContractReviewResponse
        /// </returns>
        public CreateContractReviewResponse CreateContractReview(CreateContractReviewRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateContractReviewHeaders headers = new CreateContractReviewHeaders();
            return CreateContractReviewWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>智能法务发起合同审查</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractReviewRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateContractReviewResponse
        /// </returns>
        public async Task<CreateContractReviewResponse> CreateContractReviewAsync(CreateContractReviewRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateContractReviewHeaders headers = new CreateContractReviewHeaders();
            return await CreateContractReviewWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同审查任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractReviewTaskRequest
        /// </param>
        /// <param name="headers">
        /// CreateContractReviewTaskHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateContractReviewTaskResponse
        /// </returns>
        public CreateContractReviewTaskResponse CreateContractReviewTaskWithOptions(CreateContractReviewTaskRequest request, CreateContractReviewTaskHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFile))
            {
                body["contractFile"] = request.ContractFile;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFileDownloadUrl))
            {
                body["contractFileDownloadUrl"] = request.ContractFileDownloadUrl;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFileName))
            {
                body["contractFileName"] = request.ContractFileName;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileSource))
            {
                body["fileSource"] = request.FileSource;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewCustomRules))
            {
                body["reviewCustomRules"] = request.ReviewCustomRules;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RuleType))
            {
                body["ruleType"] = request.RuleType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Standpoint))
            {
                body["standpoint"] = request.Standpoint;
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
                Action = "CreateContractReviewTask",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/reviewTasks",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateContractReviewTaskResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同审查任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractReviewTaskRequest
        /// </param>
        /// <param name="headers">
        /// CreateContractReviewTaskHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateContractReviewTaskResponse
        /// </returns>
        public async Task<CreateContractReviewTaskResponse> CreateContractReviewTaskWithOptionsAsync(CreateContractReviewTaskRequest request, CreateContractReviewTaskHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFile))
            {
                body["contractFile"] = request.ContractFile;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFileDownloadUrl))
            {
                body["contractFileDownloadUrl"] = request.ContractFileDownloadUrl;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractFileName))
            {
                body["contractFileName"] = request.ContractFileName;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileSource))
            {
                body["fileSource"] = request.FileSource;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewCustomRules))
            {
                body["reviewCustomRules"] = request.ReviewCustomRules;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RuleType))
            {
                body["ruleType"] = request.RuleType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Standpoint))
            {
                body["standpoint"] = request.Standpoint;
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
                Action = "CreateContractReviewTask",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/reviewTasks",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateContractReviewTaskResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同审查任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractReviewTaskRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateContractReviewTaskResponse
        /// </returns>
        public CreateContractReviewTaskResponse CreateContractReviewTask(CreateContractReviewTaskRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateContractReviewTaskHeaders headers = new CreateContractReviewTaskHeaders();
            return CreateContractReviewTaskWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建合同审查任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateContractReviewTaskRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateContractReviewTaskResponse
        /// </returns>
        public async Task<CreateContractReviewTaskResponse> CreateContractReviewTaskAsync(CreateContractReviewTaskRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateContractReviewTaskHeaders headers = new CreateContractReviewTaskHeaders();
            return await CreateContractReviewTaskWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建自定义审查清单</para>
        /// </summary>
        /// 
        /// <param name="tmpReq">
        /// CreateReviewChecklistRequest
        /// </param>
        /// <param name="headers">
        /// CreateReviewChecklistHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateReviewChecklistResponse
        /// </returns>
        public CreateReviewChecklistResponse CreateReviewChecklistWithOptions(CreateReviewChecklistRequest tmpReq, CreateReviewChecklistHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(tmpReq);
            CreateReviewChecklistShrinkRequest request = new CreateReviewChecklistShrinkRequest();
            AlibabaCloud.OpenApiUtil.Client.Convert(tmpReq, request);
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(tmpReq.Rules))
            {
                request.RulesShrink = AlibabaCloud.OpenApiUtil.Client.ArrayToStringWithSpecifiedStyle(tmpReq.Rules, "rules", "json");
            }
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corp_id"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Name))
            {
                body["name"] = request.Name;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RulesShrink))
            {
                body["rules"] = request.RulesShrink;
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
                Action = "CreateReviewChecklist",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/api/review-rules/checklists",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateReviewChecklistResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建自定义审查清单</para>
        /// </summary>
        /// 
        /// <param name="tmpReq">
        /// CreateReviewChecklistRequest
        /// </param>
        /// <param name="headers">
        /// CreateReviewChecklistHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateReviewChecklistResponse
        /// </returns>
        public async Task<CreateReviewChecklistResponse> CreateReviewChecklistWithOptionsAsync(CreateReviewChecklistRequest tmpReq, CreateReviewChecklistHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(tmpReq);
            CreateReviewChecklistShrinkRequest request = new CreateReviewChecklistShrinkRequest();
            AlibabaCloud.OpenApiUtil.Client.Convert(tmpReq, request);
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(tmpReq.Rules))
            {
                request.RulesShrink = AlibabaCloud.OpenApiUtil.Client.ArrayToStringWithSpecifiedStyle(tmpReq.Rules, "rules", "json");
            }
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corp_id"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Name))
            {
                body["name"] = request.Name;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RulesShrink))
            {
                body["rules"] = request.RulesShrink;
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
                Action = "CreateReviewChecklist",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/api/review-rules/checklists",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateReviewChecklistResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建自定义审查清单</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateReviewChecklistRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateReviewChecklistResponse
        /// </returns>
        public CreateReviewChecklistResponse CreateReviewChecklist(CreateReviewChecklistRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateReviewChecklistHeaders headers = new CreateReviewChecklistHeaders();
            return CreateReviewChecklistWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建自定义审查清单</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateReviewChecklistRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateReviewChecklistResponse
        /// </returns>
        public async Task<CreateReviewChecklistResponse> CreateReviewChecklistAsync(CreateReviewChecklistRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateReviewChecklistHeaders headers = new CreateReviewChecklistHeaders();
            return await CreateReviewChecklistWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建签署流程</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateSignFlowRequest
        /// </param>
        /// <param name="headers">
        /// CreateSignFlowHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateSignFlowResponse
        /// </returns>
        public CreateSignFlowResponse CreateSignFlowWithOptions(CreateSignFlowRequest request, CreateSignFlowHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.BizFlowId))
            {
                body["bizFlowId"] = request.BizFlowId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SignDocs))
            {
                body["signDocs"] = request.SignDocs;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SignFlowConfig))
            {
                body["signFlowConfig"] = request.SignFlowConfig;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SignFlowInitiator))
            {
                body["signFlowInitiator"] = request.SignFlowInitiator;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Signers))
            {
                body["signers"] = request.Signers;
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
                Action = "CreateSignFlow",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/dingEsign/signFlow",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateSignFlowResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建签署流程</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateSignFlowRequest
        /// </param>
        /// <param name="headers">
        /// CreateSignFlowHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateSignFlowResponse
        /// </returns>
        public async Task<CreateSignFlowResponse> CreateSignFlowWithOptionsAsync(CreateSignFlowRequest request, CreateSignFlowHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.BizFlowId))
            {
                body["bizFlowId"] = request.BizFlowId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SignDocs))
            {
                body["signDocs"] = request.SignDocs;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SignFlowConfig))
            {
                body["signFlowConfig"] = request.SignFlowConfig;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SignFlowInitiator))
            {
                body["signFlowInitiator"] = request.SignFlowInitiator;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Signers))
            {
                body["signers"] = request.Signers;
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
                Action = "CreateSignFlow",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/dingEsign/signFlow",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateSignFlowResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建签署流程</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateSignFlowRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateSignFlowResponse
        /// </returns>
        public CreateSignFlowResponse CreateSignFlow(CreateSignFlowRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateSignFlowHeaders headers = new CreateSignFlowHeaders();
            return CreateSignFlowWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>创建签署流程</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateSignFlowRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateSignFlowResponse
        /// </returns>
        public async Task<CreateSignFlowResponse> CreateSignFlowAsync(CreateSignFlowRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateSignFlowHeaders headers = new CreateSignFlowHeaders();
            return await CreateSignFlowWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>模版合成文件任务创建接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateTemplateProcessTaskRequest
        /// </param>
        /// <param name="headers">
        /// CreateTemplateProcessTaskHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateTemplateProcessTaskResponse
        /// </returns>
        public CreateTemplateProcessTaskResponse CreateTemplateProcessTaskWithOptions(CreateTemplateProcessTaskRequest request, CreateTemplateProcessTaskHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FillData))
            {
                body["fillData"] = request.FillData;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FormId))
            {
                body["formId"] = request.FormId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Mode))
            {
                body["mode"] = request.Mode;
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
                Action = "CreateTemplateProcessTask",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/template/file/createTask",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateTemplateProcessTaskResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>模版合成文件任务创建接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateTemplateProcessTaskRequest
        /// </param>
        /// <param name="headers">
        /// CreateTemplateProcessTaskHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateTemplateProcessTaskResponse
        /// </returns>
        public async Task<CreateTemplateProcessTaskResponse> CreateTemplateProcessTaskWithOptionsAsync(CreateTemplateProcessTaskRequest request, CreateTemplateProcessTaskHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FillData))
            {
                body["fillData"] = request.FillData;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FormId))
            {
                body["formId"] = request.FormId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Mode))
            {
                body["mode"] = request.Mode;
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
                Action = "CreateTemplateProcessTask",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/template/file/createTask",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateTemplateProcessTaskResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>模版合成文件任务创建接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateTemplateProcessTaskRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateTemplateProcessTaskResponse
        /// </returns>
        public CreateTemplateProcessTaskResponse CreateTemplateProcessTask(CreateTemplateProcessTaskRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateTemplateProcessTaskHeaders headers = new CreateTemplateProcessTaskHeaders();
            return CreateTemplateProcessTaskWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>模版合成文件任务创建接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateTemplateProcessTaskRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateTemplateProcessTaskResponse
        /// </returns>
        public async Task<CreateTemplateProcessTaskResponse> CreateTemplateProcessTaskAsync(CreateTemplateProcessTaskRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateTemplateProcessTaskHeaders headers = new CreateTemplateProcessTaskHeaders();
            return await CreateTemplateProcessTaskWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>通过模板发起电子签署流程</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateTemplateSignFlowRequest
        /// </param>
        /// <param name="headers">
        /// CreateTemplateSignFlowHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateTemplateSignFlowResponse
        /// </returns>
        public CreateTemplateSignFlowResponse CreateTemplateSignFlowWithOptions(CreateTemplateSignFlowRequest request, CreateTemplateSignFlowHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.BizFlowId))
            {
                body["bizFlowId"] = request.BizFlowId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FillerAssignments))
            {
                body["fillerAssignments"] = request.FillerAssignments;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.PrefillData))
            {
                body["prefillData"] = request.PrefillData;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SignFlowConfig))
            {
                body["signFlowConfig"] = request.SignFlowConfig;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SignFlowInitiator))
            {
                body["signFlowInitiator"] = request.SignFlowInitiator;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SignerAssignments))
            {
                body["signerAssignments"] = request.SignerAssignments;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.TemplateId))
            {
                body["templateId"] = request.TemplateId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UserId))
            {
                body["userId"] = request.UserId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.VersionId))
            {
                body["versionId"] = request.VersionId;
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
                Action = "CreateTemplateSignFlow",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/dingEsign/templateSignFlow",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateTemplateSignFlowResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>通过模板发起电子签署流程</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateTemplateSignFlowRequest
        /// </param>
        /// <param name="headers">
        /// CreateTemplateSignFlowHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// CreateTemplateSignFlowResponse
        /// </returns>
        public async Task<CreateTemplateSignFlowResponse> CreateTemplateSignFlowWithOptionsAsync(CreateTemplateSignFlowRequest request, CreateTemplateSignFlowHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.BizFlowId))
            {
                body["bizFlowId"] = request.BizFlowId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FillerAssignments))
            {
                body["fillerAssignments"] = request.FillerAssignments;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.PrefillData))
            {
                body["prefillData"] = request.PrefillData;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SignFlowConfig))
            {
                body["signFlowConfig"] = request.SignFlowConfig;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SignFlowInitiator))
            {
                body["signFlowInitiator"] = request.SignFlowInitiator;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SignerAssignments))
            {
                body["signerAssignments"] = request.SignerAssignments;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.TemplateId))
            {
                body["templateId"] = request.TemplateId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UserId))
            {
                body["userId"] = request.UserId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.VersionId))
            {
                body["versionId"] = request.VersionId;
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
                Action = "CreateTemplateSignFlow",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/dingEsign/templateSignFlow",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<CreateTemplateSignFlowResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>通过模板发起电子签署流程</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateTemplateSignFlowRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateTemplateSignFlowResponse
        /// </returns>
        public CreateTemplateSignFlowResponse CreateTemplateSignFlow(CreateTemplateSignFlowRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateTemplateSignFlowHeaders headers = new CreateTemplateSignFlowHeaders();
            return CreateTemplateSignFlowWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>通过模板发起电子签署流程</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// CreateTemplateSignFlowRequest
        /// </param>
        /// 
        /// <returns>
        /// CreateTemplateSignFlowResponse
        /// </returns>
        public async Task<CreateTemplateSignFlowResponse> CreateTemplateSignFlowAsync(CreateTemplateSignFlowRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            CreateTemplateSignFlowHeaders headers = new CreateTemplateSignFlowHeaders();
            return await CreateTemplateSignFlowWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>删除审查清单里的自定义规则</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// DeleteChecklistRuleRequest
        /// </param>
        /// <param name="headers">
        /// DeleteChecklistRuleHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// DeleteChecklistRuleResponse
        /// </returns>
        public DeleteChecklistRuleResponse DeleteChecklistRuleWithOptions(string ruleId, string checklistId, DeleteChecklistRuleRequest request, DeleteChecklistRuleHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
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
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "DeleteChecklistRule",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/api/review-rules/checklists/" + checklistId + "/rules/" + ruleId,
                Method = "DELETE",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<DeleteChecklistRuleResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>删除审查清单里的自定义规则</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// DeleteChecklistRuleRequest
        /// </param>
        /// <param name="headers">
        /// DeleteChecklistRuleHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// DeleteChecklistRuleResponse
        /// </returns>
        public async Task<DeleteChecklistRuleResponse> DeleteChecklistRuleWithOptionsAsync(string ruleId, string checklistId, DeleteChecklistRuleRequest request, DeleteChecklistRuleHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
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
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "DeleteChecklistRule",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/api/review-rules/checklists/" + checklistId + "/rules/" + ruleId,
                Method = "DELETE",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<DeleteChecklistRuleResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>删除审查清单里的自定义规则</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// DeleteChecklistRuleRequest
        /// </param>
        /// 
        /// <returns>
        /// DeleteChecklistRuleResponse
        /// </returns>
        public DeleteChecklistRuleResponse DeleteChecklistRule(string ruleId, string checklistId, DeleteChecklistRuleRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            DeleteChecklistRuleHeaders headers = new DeleteChecklistRuleHeaders();
            return DeleteChecklistRuleWithOptions(ruleId, checklistId, request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>删除审查清单里的自定义规则</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// DeleteChecklistRuleRequest
        /// </param>
        /// 
        /// <returns>
        /// DeleteChecklistRuleResponse
        /// </returns>
        public async Task<DeleteChecklistRuleResponse> DeleteChecklistRuleAsync(string ruleId, string checklistId, DeleteChecklistRuleRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            DeleteChecklistRuleHeaders headers = new DeleteChecklistRuleHeaders();
            return await DeleteChecklistRuleWithOptionsAsync(ruleId, checklistId, request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>删除自定义审查清单</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// DeleteReviewChecklistRequest
        /// </param>
        /// <param name="headers">
        /// DeleteReviewChecklistHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// DeleteReviewChecklistResponse
        /// </returns>
        public DeleteReviewChecklistResponse DeleteReviewChecklistWithOptions(string checklistId, DeleteReviewChecklistRequest request, DeleteReviewChecklistHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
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
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "DeleteReviewChecklist",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/api/review-rules/checklists/" + checklistId,
                Method = "DELETE",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<DeleteReviewChecklistResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>删除自定义审查清单</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// DeleteReviewChecklistRequest
        /// </param>
        /// <param name="headers">
        /// DeleteReviewChecklistHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// DeleteReviewChecklistResponse
        /// </returns>
        public async Task<DeleteReviewChecklistResponse> DeleteReviewChecklistWithOptionsAsync(string checklistId, DeleteReviewChecklistRequest request, DeleteReviewChecklistHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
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
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "DeleteReviewChecklist",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/api/review-rules/checklists/" + checklistId,
                Method = "DELETE",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<DeleteReviewChecklistResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>删除自定义审查清单</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// DeleteReviewChecklistRequest
        /// </param>
        /// 
        /// <returns>
        /// DeleteReviewChecklistResponse
        /// </returns>
        public DeleteReviewChecklistResponse DeleteReviewChecklist(string checklistId, DeleteReviewChecklistRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            DeleteReviewChecklistHeaders headers = new DeleteReviewChecklistHeaders();
            return DeleteReviewChecklistWithOptions(checklistId, request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>删除自定义审查清单</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// DeleteReviewChecklistRequest
        /// </param>
        /// 
        /// <returns>
        /// DeleteReviewChecklistResponse
        /// </returns>
        public async Task<DeleteReviewChecklistResponse> DeleteReviewChecklistAsync(string checklistId, DeleteReviewChecklistRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            DeleteReviewChecklistHeaders headers = new DeleteReviewChecklistHeaders();
            return await DeleteReviewChecklistWithOptionsAsync(checklistId, request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>天谷侧查询审批单</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// EsignQueryApprovalInfoRequest
        /// </param>
        /// <param name="headers">
        /// EsignQueryApprovalInfoHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// EsignQueryApprovalInfoResponse
        /// </returns>
        public EsignQueryApprovalInfoResponse EsignQueryApprovalInfoWithOptions(EsignQueryApprovalInfoRequest request, EsignQueryApprovalInfoHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.EsignFlowId))
            {
                body["esignFlowId"] = request.EsignFlowId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "EsignQueryApprovalInfo",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/esign/approvalInfos/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<EsignQueryApprovalInfoResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>天谷侧查询审批单</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// EsignQueryApprovalInfoRequest
        /// </param>
        /// <param name="headers">
        /// EsignQueryApprovalInfoHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// EsignQueryApprovalInfoResponse
        /// </returns>
        public async Task<EsignQueryApprovalInfoResponse> EsignQueryApprovalInfoWithOptionsAsync(EsignQueryApprovalInfoRequest request, EsignQueryApprovalInfoHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.EsignFlowId))
            {
                body["esignFlowId"] = request.EsignFlowId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "EsignQueryApprovalInfo",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/esign/approvalInfos/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<EsignQueryApprovalInfoResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>天谷侧查询审批单</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// EsignQueryApprovalInfoRequest
        /// </param>
        /// 
        /// <returns>
        /// EsignQueryApprovalInfoResponse
        /// </returns>
        public EsignQueryApprovalInfoResponse EsignQueryApprovalInfo(EsignQueryApprovalInfoRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            EsignQueryApprovalInfoHeaders headers = new EsignQueryApprovalInfoHeaders();
            return EsignQueryApprovalInfoWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>天谷侧查询审批单</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// EsignQueryApprovalInfoRequest
        /// </param>
        /// 
        /// <returns>
        /// EsignQueryApprovalInfoResponse
        /// </returns>
        public async Task<EsignQueryApprovalInfoResponse> EsignQueryApprovalInfoAsync(EsignQueryApprovalInfoRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            EsignQueryApprovalInfoHeaders headers = new EsignQueryApprovalInfoHeaders();
            return await EsignQueryApprovalInfoWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>天谷侧查询授权信息接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// EsignQueryGrantInfoRequest
        /// </param>
        /// <param name="headers">
        /// EsignQueryGrantInfoHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// EsignQueryGrantInfoResponse
        /// </returns>
        public EsignQueryGrantInfoResponse EsignQueryGrantInfoWithOptions(EsignQueryGrantInfoRequest request, EsignQueryGrantInfoHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Extension))
            {
                body["extension"] = request.Extension;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "EsignQueryGrantInfo",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/esign/anthInfos/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<EsignQueryGrantInfoResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>天谷侧查询授权信息接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// EsignQueryGrantInfoRequest
        /// </param>
        /// <param name="headers">
        /// EsignQueryGrantInfoHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// EsignQueryGrantInfoResponse
        /// </returns>
        public async Task<EsignQueryGrantInfoResponse> EsignQueryGrantInfoWithOptionsAsync(EsignQueryGrantInfoRequest request, EsignQueryGrantInfoHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Extension))
            {
                body["extension"] = request.Extension;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "EsignQueryGrantInfo",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/esign/anthInfos/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<EsignQueryGrantInfoResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>天谷侧查询授权信息接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// EsignQueryGrantInfoRequest
        /// </param>
        /// 
        /// <returns>
        /// EsignQueryGrantInfoResponse
        /// </returns>
        public EsignQueryGrantInfoResponse EsignQueryGrantInfo(EsignQueryGrantInfoRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            EsignQueryGrantInfoHeaders headers = new EsignQueryGrantInfoHeaders();
            return EsignQueryGrantInfoWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>天谷侧查询授权信息接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// EsignQueryGrantInfoRequest
        /// </param>
        /// 
        /// <returns>
        /// EsignQueryGrantInfoResponse
        /// </returns>
        public async Task<EsignQueryGrantInfoResponse> EsignQueryGrantInfoAsync(EsignQueryGrantInfoRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            EsignQueryGrantInfoHeaders headers = new EsignQueryGrantInfoHeaders();
            return await EsignQueryGrantInfoWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>天谷侧查询获取免登信息</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// EsignQueryIdentityByTicketRequest
        /// </param>
        /// <param name="headers">
        /// EsignQueryIdentityByTicketHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// EsignQueryIdentityByTicketResponse
        /// </returns>
        public EsignQueryIdentityByTicketResponse EsignQueryIdentityByTicketWithOptions(EsignQueryIdentityByTicketRequest request, EsignQueryIdentityByTicketHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Extension))
            {
                body["extension"] = request.Extension;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Ticket))
            {
                body["ticket"] = request.Ticket;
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
                Action = "EsignQueryIdentityByTicket",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/esign/tickets/identities/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<EsignQueryIdentityByTicketResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>天谷侧查询获取免登信息</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// EsignQueryIdentityByTicketRequest
        /// </param>
        /// <param name="headers">
        /// EsignQueryIdentityByTicketHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// EsignQueryIdentityByTicketResponse
        /// </returns>
        public async Task<EsignQueryIdentityByTicketResponse> EsignQueryIdentityByTicketWithOptionsAsync(EsignQueryIdentityByTicketRequest request, EsignQueryIdentityByTicketHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Extension))
            {
                body["extension"] = request.Extension;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Ticket))
            {
                body["ticket"] = request.Ticket;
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
                Action = "EsignQueryIdentityByTicket",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/esign/tickets/identities/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<EsignQueryIdentityByTicketResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>天谷侧查询获取免登信息</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// EsignQueryIdentityByTicketRequest
        /// </param>
        /// 
        /// <returns>
        /// EsignQueryIdentityByTicketResponse
        /// </returns>
        public EsignQueryIdentityByTicketResponse EsignQueryIdentityByTicket(EsignQueryIdentityByTicketRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            EsignQueryIdentityByTicketHeaders headers = new EsignQueryIdentityByTicketHeaders();
            return EsignQueryIdentityByTicketWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>天谷侧查询获取免登信息</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// EsignQueryIdentityByTicketRequest
        /// </param>
        /// 
        /// <returns>
        /// EsignQueryIdentityByTicketResponse
        /// </returns>
        public async Task<EsignQueryIdentityByTicketResponse> EsignQueryIdentityByTicketAsync(EsignQueryIdentityByTicketRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            EsignQueryIdentityByTicketHeaders headers = new EsignQueryIdentityByTicketHeaders();
            return await EsignQueryIdentityByTicketWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>e签宝电子签事件同步回传接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// EsignSyncEventRequest
        /// </param>
        /// <param name="headers">
        /// EsignSyncEventHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// EsignSyncEventResponse
        /// </returns>
        public EsignSyncEventResponse EsignSyncEventWithOptions(EsignSyncEventRequest request, EsignSyncEventHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Action))
            {
                body["action"] = request.Action;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.EsignData))
            {
                body["esignData"] = request.EsignData;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Extension))
            {
                body["extension"] = request.Extension;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "EsignSyncEvent",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/esign/events/sync",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<EsignSyncEventResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>e签宝电子签事件同步回传接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// EsignSyncEventRequest
        /// </param>
        /// <param name="headers">
        /// EsignSyncEventHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// EsignSyncEventResponse
        /// </returns>
        public async Task<EsignSyncEventResponse> EsignSyncEventWithOptionsAsync(EsignSyncEventRequest request, EsignSyncEventHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Action))
            {
                body["action"] = request.Action;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.EsignData))
            {
                body["esignData"] = request.EsignData;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Extension))
            {
                body["extension"] = request.Extension;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "EsignSyncEvent",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/esign/events/sync",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<EsignSyncEventResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>e签宝电子签事件同步回传接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// EsignSyncEventRequest
        /// </param>
        /// 
        /// <returns>
        /// EsignSyncEventResponse
        /// </returns>
        public EsignSyncEventResponse EsignSyncEvent(EsignSyncEventRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            EsignSyncEventHeaders headers = new EsignSyncEventHeaders();
            return EsignSyncEventWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>e签宝电子签事件同步回传接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// EsignSyncEventRequest
        /// </param>
        /// 
        /// <returns>
        /// EsignSyncEventResponse
        /// </returns>
        public async Task<EsignSyncEventResponse> EsignSyncEventAsync(EsignSyncEventRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            EsignSyncEventHeaders headers = new EsignSyncEventHeaders();
            return await EsignSyncEventWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>校验钉钉用户能否访问e签宝页面接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// EsignUserVerifyRequest
        /// </param>
        /// <param name="headers">
        /// EsignUserVerifyHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// EsignUserVerifyResponse
        /// </returns>
        public EsignUserVerifyResponse EsignUserVerifyWithOptions(EsignUserVerifyRequest request, EsignUserVerifyHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "EsignUserVerify",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/esign/user/verify",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<EsignUserVerifyResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>校验钉钉用户能否访问e签宝页面接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// EsignUserVerifyRequest
        /// </param>
        /// <param name="headers">
        /// EsignUserVerifyHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// EsignUserVerifyResponse
        /// </returns>
        public async Task<EsignUserVerifyResponse> EsignUserVerifyWithOptionsAsync(EsignUserVerifyRequest request, EsignUserVerifyHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "EsignUserVerify",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/esign/user/verify",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<EsignUserVerifyResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>校验钉钉用户能否访问e签宝页面接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// EsignUserVerifyRequest
        /// </param>
        /// 
        /// <returns>
        /// EsignUserVerifyResponse
        /// </returns>
        public EsignUserVerifyResponse EsignUserVerify(EsignUserVerifyRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            EsignUserVerifyHeaders headers = new EsignUserVerifyHeaders();
            return EsignUserVerifyWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>校验钉钉用户能否访问e签宝页面接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// EsignUserVerifyRequest
        /// </param>
        /// 
        /// <returns>
        /// EsignUserVerifyResponse
        /// </returns>
        public async Task<EsignUserVerifyResponse> EsignUserVerifyAsync(EsignUserVerifyRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            EsignUserVerifyHeaders headers = new EsignUserVerifyHeaders();
            return await EsignUserVerifyWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>完成工单审查接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// FinishReviewOrderRequest
        /// </param>
        /// <param name="headers">
        /// FinishReviewOrderHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// FinishReviewOrderResponse
        /// </returns>
        public FinishReviewOrderResponse FinishReviewOrderWithOptions(FinishReviewOrderRequest request, FinishReviewOrderHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.EndFiles))
            {
                body["endFiles"] = request.EndFiles;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Extension))
            {
                body["extension"] = request.Extension;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.OrderId))
            {
                body["orderId"] = request.OrderId;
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
                Action = "FinishReviewOrder",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/reviews/finish",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<FinishReviewOrderResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>完成工单审查接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// FinishReviewOrderRequest
        /// </param>
        /// <param name="headers">
        /// FinishReviewOrderHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// FinishReviewOrderResponse
        /// </returns>
        public async Task<FinishReviewOrderResponse> FinishReviewOrderWithOptionsAsync(FinishReviewOrderRequest request, FinishReviewOrderHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.EndFiles))
            {
                body["endFiles"] = request.EndFiles;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Extension))
            {
                body["extension"] = request.Extension;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.OrderId))
            {
                body["orderId"] = request.OrderId;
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
                Action = "FinishReviewOrder",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/reviews/finish",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<FinishReviewOrderResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>完成工单审查接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// FinishReviewOrderRequest
        /// </param>
        /// 
        /// <returns>
        /// FinishReviewOrderResponse
        /// </returns>
        public FinishReviewOrderResponse FinishReviewOrder(FinishReviewOrderRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            FinishReviewOrderHeaders headers = new FinishReviewOrderHeaders();
            return FinishReviewOrderWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>完成工单审查接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// FinishReviewOrderRequest
        /// </param>
        /// 
        /// <returns>
        /// FinishReviewOrderResponse
        /// </returns>
        public async Task<FinishReviewOrderResponse> FinishReviewOrderAsync(FinishReviewOrderRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            FinishReviewOrderHeaders headers = new FinishReviewOrderHeaders();
            return await FinishReviewOrderWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>异步发起合同解析结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetAsyncCreateContractAnalysisRequest
        /// </param>
        /// <param name="headers">
        /// GetAsyncCreateContractAnalysisHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// GetAsyncCreateContractAnalysisResponse
        /// </returns>
        public GetAsyncCreateContractAnalysisResponse GetAsyncCreateContractAnalysisWithOptions(GetAsyncCreateContractAnalysisRequest request, GetAsyncCreateContractAnalysisHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileInfo))
            {
                body["fileInfo"] = request.FileInfo;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.OriginatorUserId))
            {
                body["originatorUserId"] = request.OriginatorUserId;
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
                Action = "GetAsyncCreateContractAnalysis",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/review/getAsyncContractAnalysisResult",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<GetAsyncCreateContractAnalysisResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>异步发起合同解析结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetAsyncCreateContractAnalysisRequest
        /// </param>
        /// <param name="headers">
        /// GetAsyncCreateContractAnalysisHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// GetAsyncCreateContractAnalysisResponse
        /// </returns>
        public async Task<GetAsyncCreateContractAnalysisResponse> GetAsyncCreateContractAnalysisWithOptionsAsync(GetAsyncCreateContractAnalysisRequest request, GetAsyncCreateContractAnalysisHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileInfo))
            {
                body["fileInfo"] = request.FileInfo;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.OriginatorUserId))
            {
                body["originatorUserId"] = request.OriginatorUserId;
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
                Action = "GetAsyncCreateContractAnalysis",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/review/getAsyncContractAnalysisResult",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<GetAsyncCreateContractAnalysisResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>异步发起合同解析结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetAsyncCreateContractAnalysisRequest
        /// </param>
        /// 
        /// <returns>
        /// GetAsyncCreateContractAnalysisResponse
        /// </returns>
        public GetAsyncCreateContractAnalysisResponse GetAsyncCreateContractAnalysis(GetAsyncCreateContractAnalysisRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            GetAsyncCreateContractAnalysisHeaders headers = new GetAsyncCreateContractAnalysisHeaders();
            return GetAsyncCreateContractAnalysisWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>异步发起合同解析结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetAsyncCreateContractAnalysisRequest
        /// </param>
        /// 
        /// <returns>
        /// GetAsyncCreateContractAnalysisResponse
        /// </returns>
        public async Task<GetAsyncCreateContractAnalysisResponse> GetAsyncCreateContractAnalysisAsync(GetAsyncCreateContractAnalysisRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            GetAsyncCreateContractAnalysisHeaders headers = new GetAsyncCreateContractAnalysisHeaders();
            return await GetAsyncCreateContractAnalysisWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取合同解析结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetContractAnalysisResultRequest
        /// </param>
        /// <param name="headers">
        /// GetContractAnalysisResultHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// GetContractAnalysisResultResponse
        /// </returns>
        public GetContractAnalysisResultResponse GetContractAnalysisResultWithOptions(GetContractAnalysisResultRequest request, GetContractAnalysisResultHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileInfo))
            {
                body["fileInfo"] = request.FileInfo;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.OriginatorUserId))
            {
                body["originatorUserId"] = request.OriginatorUserId;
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
                Action = "GetContractAnalysisResult",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/review/getContractAnalysisResult",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<GetContractAnalysisResultResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取合同解析结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetContractAnalysisResultRequest
        /// </param>
        /// <param name="headers">
        /// GetContractAnalysisResultHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// GetContractAnalysisResultResponse
        /// </returns>
        public async Task<GetContractAnalysisResultResponse> GetContractAnalysisResultWithOptionsAsync(GetContractAnalysisResultRequest request, GetContractAnalysisResultHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileInfo))
            {
                body["fileInfo"] = request.FileInfo;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.OriginatorUserId))
            {
                body["originatorUserId"] = request.OriginatorUserId;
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
                Action = "GetContractAnalysisResult",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/review/getContractAnalysisResult",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<GetContractAnalysisResultResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取合同解析结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetContractAnalysisResultRequest
        /// </param>
        /// 
        /// <returns>
        /// GetContractAnalysisResultResponse
        /// </returns>
        public GetContractAnalysisResultResponse GetContractAnalysisResult(GetContractAnalysisResultRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            GetContractAnalysisResultHeaders headers = new GetContractAnalysisResultHeaders();
            return GetContractAnalysisResultWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取合同解析结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetContractAnalysisResultRequest
        /// </param>
        /// 
        /// <returns>
        /// GetContractAnalysisResultResponse
        /// </returns>
        public async Task<GetContractAnalysisResultResponse> GetContractAnalysisResultAsync(GetContractAnalysisResultRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            GetContractAnalysisResultHeaders headers = new GetContractAnalysisResultHeaders();
            return await GetContractAnalysisResultWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>智能法务查询合同审查权益</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetContractReviewBenefitRequest
        /// </param>
        /// <param name="headers">
        /// GetContractReviewBenefitHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// GetContractReviewBenefitResponse
        /// </returns>
        public GetContractReviewBenefitResponse GetContractReviewBenefitWithOptions(GetContractReviewBenefitRequest request, GetContractReviewBenefitHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewType))
            {
                body["reviewType"] = request.ReviewType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.TaskId))
            {
                body["taskId"] = request.TaskId;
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
                Action = "GetContractReviewBenefit",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/review/getBenefit",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<GetContractReviewBenefitResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>智能法务查询合同审查权益</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetContractReviewBenefitRequest
        /// </param>
        /// <param name="headers">
        /// GetContractReviewBenefitHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// GetContractReviewBenefitResponse
        /// </returns>
        public async Task<GetContractReviewBenefitResponse> GetContractReviewBenefitWithOptionsAsync(GetContractReviewBenefitRequest request, GetContractReviewBenefitHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewType))
            {
                body["reviewType"] = request.ReviewType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.TaskId))
            {
                body["taskId"] = request.TaskId;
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
                Action = "GetContractReviewBenefit",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/review/getBenefit",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<GetContractReviewBenefitResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>智能法务查询合同审查权益</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetContractReviewBenefitRequest
        /// </param>
        /// 
        /// <returns>
        /// GetContractReviewBenefitResponse
        /// </returns>
        public GetContractReviewBenefitResponse GetContractReviewBenefit(GetContractReviewBenefitRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            GetContractReviewBenefitHeaders headers = new GetContractReviewBenefitHeaders();
            return GetContractReviewBenefitWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>智能法务查询合同审查权益</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetContractReviewBenefitRequest
        /// </param>
        /// 
        /// <returns>
        /// GetContractReviewBenefitResponse
        /// </returns>
        public async Task<GetContractReviewBenefitResponse> GetContractReviewBenefitAsync(GetContractReviewBenefitRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            GetContractReviewBenefitHeaders headers = new GetContractReviewBenefitHeaders();
            return await GetContractReviewBenefitWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>智能法务查询合同审查结果</para>
        /// </summary>
        /// 
        /// <param name="tmpReq">
        /// GetContractReviewResultRequest
        /// </param>
        /// <param name="headers">
        /// GetContractReviewResultHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// GetContractReviewResultResponse
        /// </returns>
        public GetContractReviewResultResponse GetContractReviewResultWithOptions(GetContractReviewResultRequest tmpReq, GetContractReviewResultHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(tmpReq);
            GetContractReviewResultShrinkRequest request = new GetContractReviewResultShrinkRequest();
            AlibabaCloud.OpenApiUtil.Client.Convert(tmpReq, request);
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(tmpReq.Body))
            {
                request.BodyShrink = AlibabaCloud.OpenApiUtil.Client.ArrayToStringWithSpecifiedStyle(tmpReq.Body, "body", "json");
            }
            Dictionary<string, object> query = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.BodyShrink))
            {
                query["body"] = request.BodyShrink;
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
                Action = "GetContractReviewResult",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/review/getResult",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<GetContractReviewResultResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>智能法务查询合同审查结果</para>
        /// </summary>
        /// 
        /// <param name="tmpReq">
        /// GetContractReviewResultRequest
        /// </param>
        /// <param name="headers">
        /// GetContractReviewResultHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// GetContractReviewResultResponse
        /// </returns>
        public async Task<GetContractReviewResultResponse> GetContractReviewResultWithOptionsAsync(GetContractReviewResultRequest tmpReq, GetContractReviewResultHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(tmpReq);
            GetContractReviewResultShrinkRequest request = new GetContractReviewResultShrinkRequest();
            AlibabaCloud.OpenApiUtil.Client.Convert(tmpReq, request);
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(tmpReq.Body))
            {
                request.BodyShrink = AlibabaCloud.OpenApiUtil.Client.ArrayToStringWithSpecifiedStyle(tmpReq.Body, "body", "json");
            }
            Dictionary<string, object> query = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.BodyShrink))
            {
                query["body"] = request.BodyShrink;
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
                Action = "GetContractReviewResult",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/review/getResult",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<GetContractReviewResultResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>智能法务查询合同审查结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetContractReviewResultRequest
        /// </param>
        /// 
        /// <returns>
        /// GetContractReviewResultResponse
        /// </returns>
        public GetContractReviewResultResponse GetContractReviewResult(GetContractReviewResultRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            GetContractReviewResultHeaders headers = new GetContractReviewResultHeaders();
            return GetContractReviewResultWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>智能法务查询合同审查结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetContractReviewResultRequest
        /// </param>
        /// 
        /// <returns>
        /// GetContractReviewResultResponse
        /// </returns>
        public async Task<GetContractReviewResultResponse> GetContractReviewResultAsync(GetContractReviewResultRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            GetContractReviewResultHeaders headers = new GetContractReviewResultHeaders();
            return await GetContractReviewResultWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取合同的审查结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetContractReviewResultsRequest
        /// </param>
        /// <param name="headers">
        /// GetContractReviewResultsHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// GetContractReviewResultsResponse
        /// </returns>
        public GetContractReviewResultsResponse GetContractReviewResultsWithOptions(GetContractReviewResultsRequest request, GetContractReviewResultsHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> query = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewId))
            {
                query["review_id"] = request.ReviewId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SessionId))
            {
                query["session_id"] = request.SessionId;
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
                Action = "GetContractReviewResults",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/api/review/result",
                Method = "GET",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<GetContractReviewResultsResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取合同的审查结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetContractReviewResultsRequest
        /// </param>
        /// <param name="headers">
        /// GetContractReviewResultsHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// GetContractReviewResultsResponse
        /// </returns>
        public async Task<GetContractReviewResultsResponse> GetContractReviewResultsWithOptionsAsync(GetContractReviewResultsRequest request, GetContractReviewResultsHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> query = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewId))
            {
                query["review_id"] = request.ReviewId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SessionId))
            {
                query["session_id"] = request.SessionId;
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
                Action = "GetContractReviewResults",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/api/review/result",
                Method = "GET",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<GetContractReviewResultsResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取合同的审查结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetContractReviewResultsRequest
        /// </param>
        /// 
        /// <returns>
        /// GetContractReviewResultsResponse
        /// </returns>
        public GetContractReviewResultsResponse GetContractReviewResults(GetContractReviewResultsRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            GetContractReviewResultsHeaders headers = new GetContractReviewResultsHeaders();
            return GetContractReviewResultsWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取合同的审查结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetContractReviewResultsRequest
        /// </param>
        /// 
        /// <returns>
        /// GetContractReviewResultsResponse
        /// </returns>
        public async Task<GetContractReviewResultsResponse> GetContractReviewResultsAsync(GetContractReviewResultsRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            GetContractReviewResultsHeaders headers = new GetContractReviewResultsHeaders();
            return await GetContractReviewResultsWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取合同的审查状态</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetContractReviewStatusRequest
        /// </param>
        /// <param name="headers">
        /// GetContractReviewStatusHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// GetContractReviewStatusResponse
        /// </returns>
        public GetContractReviewStatusResponse GetContractReviewStatusWithOptions(GetContractReviewStatusRequest request, GetContractReviewStatusHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> query = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewId))
            {
                query["review_id"] = request.ReviewId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SessionId))
            {
                query["session_id"] = request.SessionId;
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
                Action = "GetContractReviewStatus",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/api/review/status",
                Method = "GET",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<GetContractReviewStatusResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取合同的审查状态</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetContractReviewStatusRequest
        /// </param>
        /// <param name="headers">
        /// GetContractReviewStatusHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// GetContractReviewStatusResponse
        /// </returns>
        public async Task<GetContractReviewStatusResponse> GetContractReviewStatusWithOptionsAsync(GetContractReviewStatusRequest request, GetContractReviewStatusHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> query = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewId))
            {
                query["review_id"] = request.ReviewId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SessionId))
            {
                query["session_id"] = request.SessionId;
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
                Action = "GetContractReviewStatus",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/api/review/status",
                Method = "GET",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<GetContractReviewStatusResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取合同的审查状态</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetContractReviewStatusRequest
        /// </param>
        /// 
        /// <returns>
        /// GetContractReviewStatusResponse
        /// </returns>
        public GetContractReviewStatusResponse GetContractReviewStatus(GetContractReviewStatusRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            GetContractReviewStatusHeaders headers = new GetContractReviewStatusHeaders();
            return GetContractReviewStatusWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取合同的审查状态</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetContractReviewStatusRequest
        /// </param>
        /// 
        /// <returns>
        /// GetContractReviewStatusResponse
        /// </returns>
        public async Task<GetContractReviewStatusResponse> GetContractReviewStatusAsync(GetContractReviewStatusRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            GetContractReviewStatusHeaders headers = new GetContractReviewStatusHeaders();
            return await GetContractReviewStatusWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取合同主体风险结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetContractSubjectRiskResultRequest
        /// </param>
        /// <param name="headers">
        /// GetContractSubjectRiskResultHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// GetContractSubjectRiskResultResponse
        /// </returns>
        public GetContractSubjectRiskResultResponse GetContractSubjectRiskResultWithOptions(GetContractSubjectRiskResultRequest request, GetContractSubjectRiskResultHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewType))
            {
                body["reviewType"] = request.ReviewType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.TaskId))
            {
                body["taskId"] = request.TaskId;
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
                Action = "GetContractSubjectRiskResult",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/review/getSubjectRiskResult",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<GetContractSubjectRiskResultResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取合同主体风险结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetContractSubjectRiskResultRequest
        /// </param>
        /// <param name="headers">
        /// GetContractSubjectRiskResultHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// GetContractSubjectRiskResultResponse
        /// </returns>
        public async Task<GetContractSubjectRiskResultResponse> GetContractSubjectRiskResultWithOptionsAsync(GetContractSubjectRiskResultRequest request, GetContractSubjectRiskResultHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewType))
            {
                body["reviewType"] = request.ReviewType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.TaskId))
            {
                body["taskId"] = request.TaskId;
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
                Action = "GetContractSubjectRiskResult",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/review/getSubjectRiskResult",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<GetContractSubjectRiskResultResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取合同主体风险结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetContractSubjectRiskResultRequest
        /// </param>
        /// 
        /// <returns>
        /// GetContractSubjectRiskResultResponse
        /// </returns>
        public GetContractSubjectRiskResultResponse GetContractSubjectRiskResult(GetContractSubjectRiskResultRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            GetContractSubjectRiskResultHeaders headers = new GetContractSubjectRiskResultHeaders();
            return GetContractSubjectRiskResultWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取合同主体风险结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetContractSubjectRiskResultRequest
        /// </param>
        /// 
        /// <returns>
        /// GetContractSubjectRiskResultResponse
        /// </returns>
        public async Task<GetContractSubjectRiskResultResponse> GetContractSubjectRiskResultAsync(GetContractSubjectRiskResultRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            GetContractSubjectRiskResultHeaders headers = new GetContractSubjectRiskResultHeaders();
            return await GetContractSubjectRiskResultWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取流程文件下载地址</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetFileDownloadUrlRequest
        /// </param>
        /// <param name="headers">
        /// GetFileDownloadUrlHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// GetFileDownloadUrlResponse
        /// </returns>
        public GetFileDownloadUrlResponse GetFileDownloadUrlWithOptions(GetFileDownloadUrlRequest request, GetFileDownloadUrlHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.BizFlowId))
            {
                body["bizFlowId"] = request.BizFlowId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileId))
            {
                body["fileId"] = request.FileId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SignFlowId))
            {
                body["signFlowId"] = request.SignFlowId;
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
                Action = "GetFileDownloadUrl",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/dingEsign/signFlow/files/downloadUrls",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<GetFileDownloadUrlResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取流程文件下载地址</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetFileDownloadUrlRequest
        /// </param>
        /// <param name="headers">
        /// GetFileDownloadUrlHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// GetFileDownloadUrlResponse
        /// </returns>
        public async Task<GetFileDownloadUrlResponse> GetFileDownloadUrlWithOptionsAsync(GetFileDownloadUrlRequest request, GetFileDownloadUrlHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.BizFlowId))
            {
                body["bizFlowId"] = request.BizFlowId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileId))
            {
                body["fileId"] = request.FileId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SignFlowId))
            {
                body["signFlowId"] = request.SignFlowId;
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
                Action = "GetFileDownloadUrl",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/dingEsign/signFlow/files/downloadUrls",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<GetFileDownloadUrlResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取流程文件下载地址</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetFileDownloadUrlRequest
        /// </param>
        /// 
        /// <returns>
        /// GetFileDownloadUrlResponse
        /// </returns>
        public GetFileDownloadUrlResponse GetFileDownloadUrl(GetFileDownloadUrlRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            GetFileDownloadUrlHeaders headers = new GetFileDownloadUrlHeaders();
            return GetFileDownloadUrlWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取流程文件下载地址</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetFileDownloadUrlRequest
        /// </param>
        /// 
        /// <returns>
        /// GetFileDownloadUrlResponse
        /// </returns>
        public async Task<GetFileDownloadUrlResponse> GetFileDownloadUrlAsync(GetFileDownloadUrlRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            GetFileDownloadUrlHeaders headers = new GetFileDownloadUrlHeaders();
            return await GetFileDownloadUrlWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取自定义审查清单</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetReviewChecklistRequest
        /// </param>
        /// <param name="headers">
        /// GetReviewChecklistHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// GetReviewChecklistResponse
        /// </returns>
        public GetReviewChecklistResponse GetReviewChecklistWithOptions(string checklistId, GetReviewChecklistRequest request, GetReviewChecklistHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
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
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "GetReviewChecklist",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/api/review-rules/checklists/" + checklistId,
                Method = "GET",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<GetReviewChecklistResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取自定义审查清单</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetReviewChecklistRequest
        /// </param>
        /// <param name="headers">
        /// GetReviewChecklistHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// GetReviewChecklistResponse
        /// </returns>
        public async Task<GetReviewChecklistResponse> GetReviewChecklistWithOptionsAsync(string checklistId, GetReviewChecklistRequest request, GetReviewChecklistHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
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
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "GetReviewChecklist",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/api/review-rules/checklists/" + checklistId,
                Method = "GET",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<GetReviewChecklistResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取自定义审查清单</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetReviewChecklistRequest
        /// </param>
        /// 
        /// <returns>
        /// GetReviewChecklistResponse
        /// </returns>
        public GetReviewChecklistResponse GetReviewChecklist(string checklistId, GetReviewChecklistRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            GetReviewChecklistHeaders headers = new GetReviewChecklistHeaders();
            return GetReviewChecklistWithOptions(checklistId, request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>获取自定义审查清单</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// GetReviewChecklistRequest
        /// </param>
        /// 
        /// <returns>
        /// GetReviewChecklistResponse
        /// </returns>
        public async Task<GetReviewChecklistResponse> GetReviewChecklistAsync(string checklistId, GetReviewChecklistRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            GetReviewChecklistHeaders headers = new GetReviewChecklistHeaders();
            return await GetReviewChecklistWithOptionsAsync(checklistId, request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>列出企业审查清单</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// ListReviewChecklistsRequest
        /// </param>
        /// <param name="headers">
        /// ListReviewChecklistsHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// ListReviewChecklistsResponse
        /// </returns>
        public ListReviewChecklistsResponse ListReviewChecklistsWithOptions(ListReviewChecklistsRequest request, ListReviewChecklistsHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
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
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "ListReviewChecklists",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/api/review-rules/checklists",
                Method = "GET",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<ListReviewChecklistsResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>列出企业审查清单</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// ListReviewChecklistsRequest
        /// </param>
        /// <param name="headers">
        /// ListReviewChecklistsHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// ListReviewChecklistsResponse
        /// </returns>
        public async Task<ListReviewChecklistsResponse> ListReviewChecklistsWithOptionsAsync(ListReviewChecklistsRequest request, ListReviewChecklistsHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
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
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "ListReviewChecklists",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/api/review-rules/checklists",
                Method = "GET",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<ListReviewChecklistsResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>列出企业审查清单</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// ListReviewChecklistsRequest
        /// </param>
        /// 
        /// <returns>
        /// ListReviewChecklistsResponse
        /// </returns>
        public ListReviewChecklistsResponse ListReviewChecklists(ListReviewChecklistsRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            ListReviewChecklistsHeaders headers = new ListReviewChecklistsHeaders();
            return ListReviewChecklistsWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>列出企业审查清单</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// ListReviewChecklistsRequest
        /// </param>
        /// 
        /// <returns>
        /// ListReviewChecklistsResponse
        /// </returns>
        public async Task<ListReviewChecklistsResponse> ListReviewChecklistsAsync(ListReviewChecklistsRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            ListReviewChecklistsHeaders headers = new ListReviewChecklistsHeaders();
            return await ListReviewChecklistsWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>开通电子签免费试用</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// OpenEsignFreeTrailRequest
        /// </param>
        /// <param name="headers">
        /// OpenEsignFreeTrailHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// OpenEsignFreeTrailResponse
        /// </returns>
        public OpenEsignFreeTrailResponse OpenEsignFreeTrailWithOptions(OpenEsignFreeTrailRequest request, OpenEsignFreeTrailHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Extension))
            {
                body["extension"] = request.Extension;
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
                Action = "OpenEsignFreeTrail",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/openEsignFreeTrail",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<OpenEsignFreeTrailResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>开通电子签免费试用</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// OpenEsignFreeTrailRequest
        /// </param>
        /// <param name="headers">
        /// OpenEsignFreeTrailHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// OpenEsignFreeTrailResponse
        /// </returns>
        public async Task<OpenEsignFreeTrailResponse> OpenEsignFreeTrailWithOptionsAsync(OpenEsignFreeTrailRequest request, OpenEsignFreeTrailHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Extension))
            {
                body["extension"] = request.Extension;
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
                Action = "OpenEsignFreeTrail",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/openEsignFreeTrail",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<OpenEsignFreeTrailResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>开通电子签免费试用</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// OpenEsignFreeTrailRequest
        /// </param>
        /// 
        /// <returns>
        /// OpenEsignFreeTrailResponse
        /// </returns>
        public OpenEsignFreeTrailResponse OpenEsignFreeTrail(OpenEsignFreeTrailRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            OpenEsignFreeTrailHeaders headers = new OpenEsignFreeTrailHeaders();
            return OpenEsignFreeTrailWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>开通电子签免费试用</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// OpenEsignFreeTrailRequest
        /// </param>
        /// 
        /// <returns>
        /// OpenEsignFreeTrailResponse
        /// </returns>
        public async Task<OpenEsignFreeTrailResponse> OpenEsignFreeTrailAsync(OpenEsignFreeTrailRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            OpenEsignFreeTrailHeaders headers = new OpenEsignFreeTrailHeaders();
            return await OpenEsignFreeTrailWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>e签宝查询智能合同版本接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryAdvancedContractVersionRequest
        /// </param>
        /// <param name="headers">
        /// QueryAdvancedContractVersionHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryAdvancedContractVersionResponse
        /// </returns>
        public QueryAdvancedContractVersionResponse QueryAdvancedContractVersionWithOptions(QueryAdvancedContractVersionRequest request, QueryAdvancedContractVersionHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Extension))
            {
                body["extension"] = request.Extension;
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
                Action = "QueryAdvancedContractVersion",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/versions/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryAdvancedContractVersionResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>e签宝查询智能合同版本接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryAdvancedContractVersionRequest
        /// </param>
        /// <param name="headers">
        /// QueryAdvancedContractVersionHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryAdvancedContractVersionResponse
        /// </returns>
        public async Task<QueryAdvancedContractVersionResponse> QueryAdvancedContractVersionWithOptionsAsync(QueryAdvancedContractVersionRequest request, QueryAdvancedContractVersionHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Extension))
            {
                body["extension"] = request.Extension;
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
                Action = "QueryAdvancedContractVersion",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/versions/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryAdvancedContractVersionResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>e签宝查询智能合同版本接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryAdvancedContractVersionRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryAdvancedContractVersionResponse
        /// </returns>
        public QueryAdvancedContractVersionResponse QueryAdvancedContractVersion(QueryAdvancedContractVersionRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryAdvancedContractVersionHeaders headers = new QueryAdvancedContractVersionHeaders();
            return QueryAdvancedContractVersionWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>e签宝查询智能合同版本接口</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryAdvancedContractVersionRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryAdvancedContractVersionResponse
        /// </returns>
        public async Task<QueryAdvancedContractVersionResponse> QueryAdvancedContractVersionAsync(QueryAdvancedContractVersionRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryAdvancedContractVersionHeaders headers = new QueryAdvancedContractVersionHeaders();
            return await QueryAdvancedContractVersionWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同比对结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractAppsCompareResultRequest
        /// </param>
        /// <param name="headers">
        /// QueryContractAppsCompareResultHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryContractAppsCompareResultResponse
        /// </returns>
        public QueryContractAppsCompareResultResponse QueryContractAppsCompareResultWithOptions(QueryContractAppsCompareResultRequest request, QueryContractAppsCompareResultHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CompareTaskId))
            {
                body["compareTaskId"] = request.CompareTaskId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "QueryContractAppsCompareResult",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/apps/comparisonResults/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryContractAppsCompareResultResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同比对结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractAppsCompareResultRequest
        /// </param>
        /// <param name="headers">
        /// QueryContractAppsCompareResultHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryContractAppsCompareResultResponse
        /// </returns>
        public async Task<QueryContractAppsCompareResultResponse> QueryContractAppsCompareResultWithOptionsAsync(QueryContractAppsCompareResultRequest request, QueryContractAppsCompareResultHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CompareTaskId))
            {
                body["compareTaskId"] = request.CompareTaskId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "QueryContractAppsCompareResult",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/apps/comparisonResults/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryContractAppsCompareResultResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同比对结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractAppsCompareResultRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryContractAppsCompareResultResponse
        /// </returns>
        public QueryContractAppsCompareResultResponse QueryContractAppsCompareResult(QueryContractAppsCompareResultRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryContractAppsCompareResultHeaders headers = new QueryContractAppsCompareResultHeaders();
            return QueryContractAppsCompareResultWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同比对结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractAppsCompareResultRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryContractAppsCompareResultResponse
        /// </returns>
        public async Task<QueryContractAppsCompareResultResponse> QueryContractAppsCompareResultAsync(QueryContractAppsCompareResultRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryContractAppsCompareResultHeaders headers = new QueryContractAppsCompareResultHeaders();
            return await QueryContractAppsCompareResultWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同提取结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractAppsExtractResultRequest
        /// </param>
        /// <param name="headers">
        /// QueryContractAppsExtractResultHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryContractAppsExtractResultResponse
        /// </returns>
        public QueryContractAppsExtractResultResponse QueryContractAppsExtractResultWithOptions(QueryContractAppsExtractResultRequest request, QueryContractAppsExtractResultHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ExtractTaskId))
            {
                body["extractTaskId"] = request.ExtractTaskId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "QueryContractAppsExtractResult",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/apps/extractResults/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryContractAppsExtractResultResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同提取结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractAppsExtractResultRequest
        /// </param>
        /// <param name="headers">
        /// QueryContractAppsExtractResultHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryContractAppsExtractResultResponse
        /// </returns>
        public async Task<QueryContractAppsExtractResultResponse> QueryContractAppsExtractResultWithOptionsAsync(QueryContractAppsExtractResultRequest request, QueryContractAppsExtractResultHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ExtractTaskId))
            {
                body["extractTaskId"] = request.ExtractTaskId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "QueryContractAppsExtractResult",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/apps/extractResults/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryContractAppsExtractResultResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同提取结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractAppsExtractResultRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryContractAppsExtractResultResponse
        /// </returns>
        public QueryContractAppsExtractResultResponse QueryContractAppsExtractResult(QueryContractAppsExtractResultRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryContractAppsExtractResultHeaders headers = new QueryContractAppsExtractResultHeaders();
            return QueryContractAppsExtractResultWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同提取结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractAppsExtractResultRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryContractAppsExtractResultResponse
        /// </returns>
        public async Task<QueryContractAppsExtractResultResponse> QueryContractAppsExtractResultAsync(QueryContractAppsExtractResultRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryContractAppsExtractResultHeaders headers = new QueryContractAppsExtractResultHeaders();
            return await QueryContractAppsExtractResultWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同审查结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractAppsReviewResultRequest
        /// </param>
        /// <param name="headers">
        /// QueryContractAppsReviewResultHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryContractAppsReviewResultResponse
        /// </returns>
        public QueryContractAppsReviewResultResponse QueryContractAppsReviewResultWithOptions(QueryContractAppsReviewResultRequest request, QueryContractAppsReviewResultHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewTaskId))
            {
                body["reviewTaskId"] = request.ReviewTaskId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "QueryContractAppsReviewResult",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/apps/reviewResults/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryContractAppsReviewResultResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同审查结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractAppsReviewResultRequest
        /// </param>
        /// <param name="headers">
        /// QueryContractAppsReviewResultHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryContractAppsReviewResultResponse
        /// </returns>
        public async Task<QueryContractAppsReviewResultResponse> QueryContractAppsReviewResultWithOptionsAsync(QueryContractAppsReviewResultRequest request, QueryContractAppsReviewResultHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewTaskId))
            {
                body["reviewTaskId"] = request.ReviewTaskId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "QueryContractAppsReviewResult",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/apps/reviewResults/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryContractAppsReviewResultResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同审查结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractAppsReviewResultRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryContractAppsReviewResultResponse
        /// </returns>
        public QueryContractAppsReviewResultResponse QueryContractAppsReviewResult(QueryContractAppsReviewResultRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryContractAppsReviewResultHeaders headers = new QueryContractAppsReviewResultHeaders();
            return QueryContractAppsReviewResultWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同审查结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractAppsReviewResultRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryContractAppsReviewResultResponse
        /// </returns>
        public async Task<QueryContractAppsReviewResultResponse> QueryContractAppsReviewResultAsync(QueryContractAppsReviewResultRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryContractAppsReviewResultHeaders headers = new QueryContractAppsReviewResultHeaders();
            return await QueryContractAppsReviewResultWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同条款抽取结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractAppsTermsExtractResultRequest
        /// </param>
        /// <param name="headers">
        /// QueryContractAppsTermsExtractResultHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryContractAppsTermsExtractResultResponse
        /// </returns>
        public QueryContractAppsTermsExtractResultResponse QueryContractAppsTermsExtractResultWithOptions(QueryContractAppsTermsExtractResultRequest request, QueryContractAppsTermsExtractResultHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ExtractTaskId))
            {
                body["extractTaskId"] = request.ExtractTaskId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "QueryContractAppsTermsExtractResult",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/apps/termsExtractResults/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryContractAppsTermsExtractResultResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同条款抽取结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractAppsTermsExtractResultRequest
        /// </param>
        /// <param name="headers">
        /// QueryContractAppsTermsExtractResultHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryContractAppsTermsExtractResultResponse
        /// </returns>
        public async Task<QueryContractAppsTermsExtractResultResponse> QueryContractAppsTermsExtractResultWithOptionsAsync(QueryContractAppsTermsExtractResultRequest request, QueryContractAppsTermsExtractResultHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ExtractTaskId))
            {
                body["extractTaskId"] = request.ExtractTaskId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "QueryContractAppsTermsExtractResult",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/apps/termsExtractResults/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryContractAppsTermsExtractResultResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同条款抽取结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractAppsTermsExtractResultRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryContractAppsTermsExtractResultResponse
        /// </returns>
        public QueryContractAppsTermsExtractResultResponse QueryContractAppsTermsExtractResult(QueryContractAppsTermsExtractResultRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryContractAppsTermsExtractResultHeaders headers = new QueryContractAppsTermsExtractResultHeaders();
            return QueryContractAppsTermsExtractResultWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同条款抽取结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractAppsTermsExtractResultRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryContractAppsTermsExtractResultResponse
        /// </returns>
        public async Task<QueryContractAppsTermsExtractResultResponse> QueryContractAppsTermsExtractResultAsync(QueryContractAppsTermsExtractResultRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryContractAppsTermsExtractResultHeaders headers = new QueryContractAppsTermsExtractResultHeaders();
            return await QueryContractAppsTermsExtractResultWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同比对任务列表</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractCompareListRequest
        /// </param>
        /// <param name="headers">
        /// QueryContractCompareListHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryContractCompareListResponse
        /// </returns>
        public QueryContractCompareListResponse QueryContractCompareListWithOptions(QueryContractCompareListRequest request, QueryContractCompareListHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.EndTime))
            {
                body["endTime"] = request.EndTime;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.PageNum))
            {
                body["pageNum"] = request.PageNum;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.PageSize))
            {
                body["pageSize"] = request.PageSize;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.StartTime))
            {
                body["startTime"] = request.StartTime;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Status))
            {
                body["status"] = request.Status;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "QueryContractCompareList",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/comparisonResults/queryList",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryContractCompareListResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同比对任务列表</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractCompareListRequest
        /// </param>
        /// <param name="headers">
        /// QueryContractCompareListHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryContractCompareListResponse
        /// </returns>
        public async Task<QueryContractCompareListResponse> QueryContractCompareListWithOptionsAsync(QueryContractCompareListRequest request, QueryContractCompareListHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.EndTime))
            {
                body["endTime"] = request.EndTime;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.PageNum))
            {
                body["pageNum"] = request.PageNum;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.PageSize))
            {
                body["pageSize"] = request.PageSize;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.StartTime))
            {
                body["startTime"] = request.StartTime;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Status))
            {
                body["status"] = request.Status;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UnionId))
            {
                body["unionId"] = request.UnionId;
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
                Action = "QueryContractCompareList",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/comparisonResults/queryList",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryContractCompareListResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同比对任务列表</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractCompareListRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryContractCompareListResponse
        /// </returns>
        public QueryContractCompareListResponse QueryContractCompareList(QueryContractCompareListRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryContractCompareListHeaders headers = new QueryContractCompareListHeaders();
            return QueryContractCompareListWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同比对任务列表</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractCompareListRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryContractCompareListResponse
        /// </returns>
        public async Task<QueryContractCompareListResponse> QueryContractCompareListAsync(QueryContractCompareListRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryContractCompareListHeaders headers = new QueryContractCompareListHeaders();
            return await QueryContractCompareListWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同比对结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractCompareResultRequest
        /// </param>
        /// <param name="headers">
        /// QueryContractCompareResultHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryContractCompareResultResponse
        /// </returns>
        public QueryContractCompareResultResponse QueryContractCompareResultWithOptions(QueryContractCompareResultRequest request, QueryContractCompareResultHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CompareTaskId))
            {
                body["compareTaskId"] = request.CompareTaskId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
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
                Action = "QueryContractCompareResult",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/comparisonResults/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryContractCompareResultResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同比对结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractCompareResultRequest
        /// </param>
        /// <param name="headers">
        /// QueryContractCompareResultHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryContractCompareResultResponse
        /// </returns>
        public async Task<QueryContractCompareResultResponse> QueryContractCompareResultWithOptionsAsync(QueryContractCompareResultRequest request, QueryContractCompareResultHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CompareTaskId))
            {
                body["compareTaskId"] = request.CompareTaskId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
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
                Action = "QueryContractCompareResult",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/comparisonResults/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryContractCompareResultResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同比对结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractCompareResultRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryContractCompareResultResponse
        /// </returns>
        public QueryContractCompareResultResponse QueryContractCompareResult(QueryContractCompareResultRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryContractCompareResultHeaders headers = new QueryContractCompareResultHeaders();
            return QueryContractCompareResultWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同比对结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractCompareResultRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryContractCompareResultResponse
        /// </returns>
        public async Task<QueryContractCompareResultResponse> QueryContractCompareResultAsync(QueryContractCompareResultRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryContractCompareResultHeaders headers = new QueryContractCompareResultHeaders();
            return await QueryContractCompareResultWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同提取结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractExtractResultRequest
        /// </param>
        /// <param name="headers">
        /// QueryContractExtractResultHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryContractExtractResultResponse
        /// </returns>
        public QueryContractExtractResultResponse QueryContractExtractResultWithOptions(QueryContractExtractResultRequest request, QueryContractExtractResultHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ExtractTaskId))
            {
                body["extractTaskId"] = request.ExtractTaskId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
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
                Action = "QueryContractExtractResult",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/extractResults/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryContractExtractResultResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同提取结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractExtractResultRequest
        /// </param>
        /// <param name="headers">
        /// QueryContractExtractResultHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryContractExtractResultResponse
        /// </returns>
        public async Task<QueryContractExtractResultResponse> QueryContractExtractResultWithOptionsAsync(QueryContractExtractResultRequest request, QueryContractExtractResultHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ExtractTaskId))
            {
                body["extractTaskId"] = request.ExtractTaskId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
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
                Action = "QueryContractExtractResult",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/extractResults/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryContractExtractResultResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同提取结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractExtractResultRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryContractExtractResultResponse
        /// </returns>
        public QueryContractExtractResultResponse QueryContractExtractResult(QueryContractExtractResultRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryContractExtractResultHeaders headers = new QueryContractExtractResultHeaders();
            return QueryContractExtractResultWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同提取结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractExtractResultRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryContractExtractResultResponse
        /// </returns>
        public async Task<QueryContractExtractResultResponse> QueryContractExtractResultAsync(QueryContractExtractResultRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryContractExtractResultHeaders headers = new QueryContractExtractResultHeaders();
            return await QueryContractExtractResultWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同审查结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractReviewResultRequest
        /// </param>
        /// <param name="headers">
        /// QueryContractReviewResultHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryContractReviewResultResponse
        /// </returns>
        public QueryContractReviewResultResponse QueryContractReviewResultWithOptions(QueryContractReviewResultRequest request, QueryContractReviewResultHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewTaskId))
            {
                body["reviewTaskId"] = request.ReviewTaskId;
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
                Action = "QueryContractReviewResult",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/reviewResults/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryContractReviewResultResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同审查结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractReviewResultRequest
        /// </param>
        /// <param name="headers">
        /// QueryContractReviewResultHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryContractReviewResultResponse
        /// </returns>
        public async Task<QueryContractReviewResultResponse> QueryContractReviewResultWithOptionsAsync(QueryContractReviewResultRequest request, QueryContractReviewResultHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReviewTaskId))
            {
                body["reviewTaskId"] = request.ReviewTaskId;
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
                Action = "QueryContractReviewResult",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/reviewResults/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryContractReviewResultResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同审查结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractReviewResultRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryContractReviewResultResponse
        /// </returns>
        public QueryContractReviewResultResponse QueryContractReviewResult(QueryContractReviewResultRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryContractReviewResultHeaders headers = new QueryContractReviewResultHeaders();
            return QueryContractReviewResultWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同审查结果</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractReviewResultRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryContractReviewResultResponse
        /// </returns>
        public async Task<QueryContractReviewResultResponse> QueryContractReviewResultAsync(QueryContractReviewResultRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryContractReviewResultHeaders headers = new QueryContractReviewResultHeaders();
            return await QueryContractReviewResultWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同电子签相关信息</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractSignInfoRequest
        /// </param>
        /// <param name="headers">
        /// QueryContractSignInfoHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryContractSignInfoResponse
        /// </returns>
        public QueryContractSignInfoResponse QueryContractSignInfoWithOptions(QueryContractSignInfoRequest request, QueryContractSignInfoHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> query = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractBizId))
            {
                query["contractBizId"] = request.ContractBizId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                query["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.StaffId))
            {
                query["staffId"] = request.StaffId;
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
                Action = "QueryContractSignInfo",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/queryContractSignInfo",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryContractSignInfoResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同电子签相关信息</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractSignInfoRequest
        /// </param>
        /// <param name="headers">
        /// QueryContractSignInfoHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryContractSignInfoResponse
        /// </returns>
        public async Task<QueryContractSignInfoResponse> QueryContractSignInfoWithOptionsAsync(QueryContractSignInfoRequest request, QueryContractSignInfoHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> query = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractBizId))
            {
                query["contractBizId"] = request.ContractBizId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                query["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.StaffId))
            {
                query["staffId"] = request.StaffId;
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
                Action = "QueryContractSignInfo",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/queryContractSignInfo",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryContractSignInfoResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同电子签相关信息</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractSignInfoRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryContractSignInfoResponse
        /// </returns>
        public QueryContractSignInfoResponse QueryContractSignInfo(QueryContractSignInfoRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryContractSignInfoHeaders headers = new QueryContractSignInfoHeaders();
            return QueryContractSignInfoWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询合同电子签相关信息</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryContractSignInfoRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryContractSignInfoResponse
        /// </returns>
        public async Task<QueryContractSignInfoResponse> QueryContractSignInfoAsync(QueryContractSignInfoRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryContractSignInfoHeaders headers = new QueryContractSignInfoHeaders();
            return await QueryContractSignInfoWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询文件合成结果 </para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryFileProcessResultRequest
        /// </param>
        /// <param name="headers">
        /// QueryFileProcessResultHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryFileProcessResultResponse
        /// </returns>
        public QueryFileProcessResultResponse QueryFileProcessResultWithOptions(QueryFileProcessResultRequest request, QueryFileProcessResultHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RenderTaskId))
            {
                body["renderTaskId"] = request.RenderTaskId;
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
                Action = "QueryFileProcessResult",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/template/file/queryResult",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryFileProcessResultResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询文件合成结果 </para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryFileProcessResultRequest
        /// </param>
        /// <param name="headers">
        /// QueryFileProcessResultHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryFileProcessResultResponse
        /// </returns>
        public async Task<QueryFileProcessResultResponse> QueryFileProcessResultWithOptionsAsync(QueryFileProcessResultRequest request, QueryFileProcessResultHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RenderTaskId))
            {
                body["renderTaskId"] = request.RenderTaskId;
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
                Action = "QueryFileProcessResult",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/template/file/queryResult",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryFileProcessResultResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询文件合成结果 </para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryFileProcessResultRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryFileProcessResultResponse
        /// </returns>
        public QueryFileProcessResultResponse QueryFileProcessResult(QueryFileProcessResultRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryFileProcessResultHeaders headers = new QueryFileProcessResultHeaders();
            return QueryFileProcessResultWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询文件合成结果 </para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryFileProcessResultRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryFileProcessResultResponse
        /// </returns>
        public async Task<QueryFileProcessResultResponse> QueryFileProcessResultAsync(QueryFileProcessResultRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryFileProcessResultHeaders headers = new QueryFileProcessResultHeaders();
            return await QueryFileProcessResultWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询签署流程详情</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QuerySignFlowDetailRequest
        /// </param>
        /// <param name="headers">
        /// QuerySignFlowDetailHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QuerySignFlowDetailResponse
        /// </returns>
        public QuerySignFlowDetailResponse QuerySignFlowDetailWithOptions(QuerySignFlowDetailRequest request, QuerySignFlowDetailHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.BizFlowId))
            {
                body["bizFlowId"] = request.BizFlowId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SignFlowId))
            {
                body["signFlowId"] = request.SignFlowId;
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
                Action = "QuerySignFlowDetail",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/dingEsign/signFlow/detail",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QuerySignFlowDetailResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询签署流程详情</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QuerySignFlowDetailRequest
        /// </param>
        /// <param name="headers">
        /// QuerySignFlowDetailHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QuerySignFlowDetailResponse
        /// </returns>
        public async Task<QuerySignFlowDetailResponse> QuerySignFlowDetailWithOptionsAsync(QuerySignFlowDetailRequest request, QuerySignFlowDetailHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.BizFlowId))
            {
                body["bizFlowId"] = request.BizFlowId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SignFlowId))
            {
                body["signFlowId"] = request.SignFlowId;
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
                Action = "QuerySignFlowDetail",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/dingEsign/signFlow/detail",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QuerySignFlowDetailResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询签署流程详情</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QuerySignFlowDetailRequest
        /// </param>
        /// 
        /// <returns>
        /// QuerySignFlowDetailResponse
        /// </returns>
        public QuerySignFlowDetailResponse QuerySignFlowDetail(QuerySignFlowDetailRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QuerySignFlowDetailHeaders headers = new QuerySignFlowDetailHeaders();
            return QuerySignFlowDetailWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询签署流程详情</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QuerySignFlowDetailRequest
        /// </param>
        /// 
        /// <returns>
        /// QuerySignFlowDetailResponse
        /// </returns>
        public async Task<QuerySignFlowDetailResponse> QuerySignFlowDetailAsync(QuerySignFlowDetailRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QuerySignFlowDetailHeaders headers = new QuerySignFlowDetailHeaders();
            return await QuerySignFlowDetailWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询签署任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QuerySignTaskRequest
        /// </param>
        /// <param name="headers">
        /// QuerySignTaskHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QuerySignTaskResponse
        /// </returns>
        public QuerySignTaskResponse QuerySignTaskWithOptions(QuerySignTaskRequest request, QuerySignTaskHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.BizFlowId))
            {
                body["bizFlowId"] = request.BizFlowId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SignFlowId))
            {
                body["signFlowId"] = request.SignFlowId;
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
                Action = "QuerySignTask",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/dingEsign/signTask/detail",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QuerySignTaskResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询签署任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QuerySignTaskRequest
        /// </param>
        /// <param name="headers">
        /// QuerySignTaskHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QuerySignTaskResponse
        /// </returns>
        public async Task<QuerySignTaskResponse> QuerySignTaskWithOptionsAsync(QuerySignTaskRequest request, QuerySignTaskHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.BizFlowId))
            {
                body["bizFlowId"] = request.BizFlowId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SignFlowId))
            {
                body["signFlowId"] = request.SignFlowId;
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
                Action = "QuerySignTask",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/dingEsign/signTask/detail",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QuerySignTaskResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询签署任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QuerySignTaskRequest
        /// </param>
        /// 
        /// <returns>
        /// QuerySignTaskResponse
        /// </returns>
        public QuerySignTaskResponse QuerySignTask(QuerySignTaskRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QuerySignTaskHeaders headers = new QuerySignTaskHeaders();
            return QuerySignTaskWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询签署任务</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QuerySignTaskRequest
        /// </param>
        /// 
        /// <returns>
        /// QuerySignTaskResponse
        /// </returns>
        public async Task<QuerySignTaskResponse> QuerySignTaskAsync(QuerySignTaskRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QuerySignTaskHeaders headers = new QuerySignTaskHeaders();
            return await QuerySignTaskWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>相对方企业风险查询</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QuerySubjectPublicRiskRequest
        /// </param>
        /// <param name="headers">
        /// map
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QuerySubjectPublicRiskResponse
        /// </returns>
        public QuerySubjectPublicRiskResponse QuerySubjectPublicRiskWithOptions(QuerySubjectPublicRiskRequest request, Dictionary<string, string> headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> query = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.BizId))
            {
                query["bizId"] = request.BizId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CompanyId))
            {
                query["companyId"] = request.CompanyId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractAmount))
            {
                query["contractAmount"] = request.ContractAmount;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractType))
            {
                query["contractType"] = request.ContractType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                query["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CreditCode))
            {
                query["creditCode"] = request.CreditCode;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.From))
            {
                query["from"] = request.From;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RegistrationNumber))
            {
                query["registrationNumber"] = request.RegistrationNumber;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.StaffId))
            {
                query["staffId"] = request.StaffId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SubjectName))
            {
                query["subjectName"] = request.SubjectName;
            }
            AlibabaCloud.OpenApiClient.Models.OpenApiRequest req = new AlibabaCloud.OpenApiClient.Models.OpenApiRequest
            {
                Headers = headers,
                Query = AlibabaCloud.OpenApiUtil.Client.Query(query),
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "QuerySubjectPublicRisk",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/subjects/risks/query",
                Method = "POST",
                AuthType = "Anonymous",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QuerySubjectPublicRiskResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>相对方企业风险查询</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QuerySubjectPublicRiskRequest
        /// </param>
        /// <param name="headers">
        /// map
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QuerySubjectPublicRiskResponse
        /// </returns>
        public async Task<QuerySubjectPublicRiskResponse> QuerySubjectPublicRiskWithOptionsAsync(QuerySubjectPublicRiskRequest request, Dictionary<string, string> headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> query = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.BizId))
            {
                query["bizId"] = request.BizId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CompanyId))
            {
                query["companyId"] = request.CompanyId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractAmount))
            {
                query["contractAmount"] = request.ContractAmount;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractType))
            {
                query["contractType"] = request.ContractType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                query["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CreditCode))
            {
                query["creditCode"] = request.CreditCode;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.From))
            {
                query["from"] = request.From;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RegistrationNumber))
            {
                query["registrationNumber"] = request.RegistrationNumber;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.StaffId))
            {
                query["staffId"] = request.StaffId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SubjectName))
            {
                query["subjectName"] = request.SubjectName;
            }
            AlibabaCloud.OpenApiClient.Models.OpenApiRequest req = new AlibabaCloud.OpenApiClient.Models.OpenApiRequest
            {
                Headers = headers,
                Query = AlibabaCloud.OpenApiUtil.Client.Query(query),
            };
            AlibabaCloud.OpenApiClient.Models.Params params_ = new AlibabaCloud.OpenApiClient.Models.Params
            {
                Action = "QuerySubjectPublicRisk",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/subjects/risks/query",
                Method = "POST",
                AuthType = "Anonymous",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QuerySubjectPublicRiskResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>相对方企业风险查询</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QuerySubjectPublicRiskRequest
        /// </param>
        /// 
        /// <returns>
        /// QuerySubjectPublicRiskResponse
        /// </returns>
        public QuerySubjectPublicRiskResponse QuerySubjectPublicRisk(QuerySubjectPublicRiskRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            Dictionary<string, string> headers = new Dictionary<string, string>(){};
            return QuerySubjectPublicRiskWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>相对方企业风险查询</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QuerySubjectPublicRiskRequest
        /// </param>
        /// 
        /// <returns>
        /// QuerySubjectPublicRiskResponse
        /// </returns>
        public async Task<QuerySubjectPublicRiskResponse> QuerySubjectPublicRiskAsync(QuerySubjectPublicRiskRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            Dictionary<string, string> headers = new Dictionary<string, string>(){};
            return await QuerySubjectPublicRiskWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询电子签模板详情</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryTemplateDetailRequest
        /// </param>
        /// <param name="headers">
        /// QueryTemplateDetailHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryTemplateDetailResponse
        /// </returns>
        public QueryTemplateDetailResponse QueryTemplateDetailWithOptions(QueryTemplateDetailRequest request, QueryTemplateDetailHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.TemplateId))
            {
                body["templateId"] = request.TemplateId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UserId))
            {
                body["userId"] = request.UserId;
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
                Action = "QueryTemplateDetail",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/dingEsign/templates/detail",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryTemplateDetailResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询电子签模板详情</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryTemplateDetailRequest
        /// </param>
        /// <param name="headers">
        /// QueryTemplateDetailHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryTemplateDetailResponse
        /// </returns>
        public async Task<QueryTemplateDetailResponse> QueryTemplateDetailWithOptionsAsync(QueryTemplateDetailRequest request, QueryTemplateDetailHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.TemplateId))
            {
                body["templateId"] = request.TemplateId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UserId))
            {
                body["userId"] = request.UserId;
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
                Action = "QueryTemplateDetail",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/dingEsign/templates/detail",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryTemplateDetailResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询电子签模板详情</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryTemplateDetailRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryTemplateDetailResponse
        /// </returns>
        public QueryTemplateDetailResponse QueryTemplateDetail(QueryTemplateDetailRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryTemplateDetailHeaders headers = new QueryTemplateDetailHeaders();
            return QueryTemplateDetailWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询电子签模板详情</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryTemplateDetailRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryTemplateDetailResponse
        /// </returns>
        public async Task<QueryTemplateDetailResponse> QueryTemplateDetailAsync(QueryTemplateDetailRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryTemplateDetailHeaders headers = new QueryTemplateDetailHeaders();
            return await QueryTemplateDetailWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询电子签模板列表</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryTemplatesRequest
        /// </param>
        /// <param name="headers">
        /// QueryTemplatesHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryTemplatesResponse
        /// </returns>
        public QueryTemplatesResponse QueryTemplatesWithOptions(QueryTemplatesRequest request, QueryTemplatesHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CompanyId))
            {
                body["companyId"] = request.CompanyId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CompanyName))
            {
                body["companyName"] = request.CompanyName;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.PageNumber))
            {
                body["pageNumber"] = request.PageNumber;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.PageSize))
            {
                body["pageSize"] = request.PageSize;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UserId))
            {
                body["userId"] = request.UserId;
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
                Action = "QueryTemplates",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/dingEsign/templates/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryTemplatesResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询电子签模板列表</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryTemplatesRequest
        /// </param>
        /// <param name="headers">
        /// QueryTemplatesHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// QueryTemplatesResponse
        /// </returns>
        public async Task<QueryTemplatesResponse> QueryTemplatesWithOptionsAsync(QueryTemplatesRequest request, QueryTemplatesHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CompanyId))
            {
                body["companyId"] = request.CompanyId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CompanyName))
            {
                body["companyName"] = request.CompanyName;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.PageNumber))
            {
                body["pageNumber"] = request.PageNumber;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.PageSize))
            {
                body["pageSize"] = request.PageSize;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UserId))
            {
                body["userId"] = request.UserId;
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
                Action = "QueryTemplates",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/dingEsign/templates/query",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<QueryTemplatesResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询电子签模板列表</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryTemplatesRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryTemplatesResponse
        /// </returns>
        public QueryTemplatesResponse QueryTemplates(QueryTemplatesRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryTemplatesHeaders headers = new QueryTemplatesHeaders();
            return QueryTemplatesWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询电子签模板列表</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// QueryTemplatesRequest
        /// </param>
        /// 
        /// <returns>
        /// QueryTemplatesResponse
        /// </returns>
        public async Task<QueryTemplatesResponse> QueryTemplatesAsync(QueryTemplatesRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            QueryTemplatesHeaders headers = new QueryTemplatesHeaders();
            return await QueryTemplatesWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询文件关键字位置</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// SearchFileKeywordPositionsRequest
        /// </param>
        /// <param name="headers">
        /// SearchFileKeywordPositionsHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// SearchFileKeywordPositionsResponse
        /// </returns>
        public SearchFileKeywordPositionsResponse SearchFileKeywordPositionsWithOptions(SearchFileKeywordPositionsRequest request, SearchFileKeywordPositionsHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileId))
            {
                body["fileId"] = request.FileId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileName))
            {
                body["fileName"] = request.FileName;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileSize))
            {
                body["fileSize"] = request.FileSize;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileType))
            {
                body["fileType"] = request.FileType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Keyword))
            {
                body["keyword"] = request.Keyword;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SpaceId))
            {
                body["spaceId"] = request.SpaceId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UserId))
            {
                body["userId"] = request.UserId;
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
                Action = "SearchFileKeywordPositions",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/dingEsign/files/keywordPositions",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<SearchFileKeywordPositionsResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询文件关键字位置</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// SearchFileKeywordPositionsRequest
        /// </param>
        /// <param name="headers">
        /// SearchFileKeywordPositionsHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// SearchFileKeywordPositionsResponse
        /// </returns>
        public async Task<SearchFileKeywordPositionsResponse> SearchFileKeywordPositionsWithOptionsAsync(SearchFileKeywordPositionsRequest request, SearchFileKeywordPositionsHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileId))
            {
                body["fileId"] = request.FileId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileName))
            {
                body["fileName"] = request.FileName;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileSize))
            {
                body["fileSize"] = request.FileSize;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileType))
            {
                body["fileType"] = request.FileType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Keyword))
            {
                body["keyword"] = request.Keyword;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RequestId))
            {
                body["requestId"] = request.RequestId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SpaceId))
            {
                body["spaceId"] = request.SpaceId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.UserId))
            {
                body["userId"] = request.UserId;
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
                Action = "SearchFileKeywordPositions",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/dingEsign/files/keywordPositions",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<SearchFileKeywordPositionsResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询文件关键字位置</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// SearchFileKeywordPositionsRequest
        /// </param>
        /// 
        /// <returns>
        /// SearchFileKeywordPositionsResponse
        /// </returns>
        public SearchFileKeywordPositionsResponse SearchFileKeywordPositions(SearchFileKeywordPositionsRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            SearchFileKeywordPositionsHeaders headers = new SearchFileKeywordPositionsHeaders();
            return SearchFileKeywordPositionsWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>查询文件关键字位置</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// SearchFileKeywordPositionsRequest
        /// </param>
        /// 
        /// <returns>
        /// SearchFileKeywordPositionsResponse
        /// </returns>
        public async Task<SearchFileKeywordPositionsResponse> SearchFileKeywordPositionsAsync(SearchFileKeywordPositionsRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            SearchFileKeywordPositionsHeaders headers = new SearchFileKeywordPositionsHeaders();
            return await SearchFileKeywordPositionsWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>发送合同相关卡片</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// SendContractCardRequest
        /// </param>
        /// <param name="headers">
        /// SendContractCardHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// SendContractCardResponse
        /// </returns>
        public SendContractCardResponse SendContractCardWithOptions(SendContractCardRequest request, SendContractCardHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CardType))
            {
                body["cardType"] = request.CardType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractInfo))
            {
                body["contractInfo"] = request.ContractInfo;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Extension))
            {
                body["extension"] = request.Extension;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ProcessInstanceId))
            {
                body["processInstanceId"] = request.ProcessInstanceId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReceiveGroups))
            {
                body["receiveGroups"] = request.ReceiveGroups;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Receivers))
            {
                body["receivers"] = request.Receivers;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Sender))
            {
                body["sender"] = request.Sender;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SyncSingleChat))
            {
                body["syncSingleChat"] = request.SyncSingleChat;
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
                Action = "SendContractCard",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/cards/send",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<SendContractCardResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>发送合同相关卡片</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// SendContractCardRequest
        /// </param>
        /// <param name="headers">
        /// SendContractCardHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// SendContractCardResponse
        /// </returns>
        public async Task<SendContractCardResponse> SendContractCardWithOptionsAsync(SendContractCardRequest request, SendContractCardHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CardType))
            {
                body["cardType"] = request.CardType;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractInfo))
            {
                body["contractInfo"] = request.ContractInfo;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Extension))
            {
                body["extension"] = request.Extension;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ProcessInstanceId))
            {
                body["processInstanceId"] = request.ProcessInstanceId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ReceiveGroups))
            {
                body["receiveGroups"] = request.ReceiveGroups;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Receivers))
            {
                body["receivers"] = request.Receivers;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Sender))
            {
                body["sender"] = request.Sender;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SyncSingleChat))
            {
                body["syncSingleChat"] = request.SyncSingleChat;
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
                Action = "SendContractCard",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/cards/send",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<SendContractCardResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>发送合同相关卡片</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// SendContractCardRequest
        /// </param>
        /// 
        /// <returns>
        /// SendContractCardResponse
        /// </returns>
        public SendContractCardResponse SendContractCard(SendContractCardRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            SendContractCardHeaders headers = new SendContractCardHeaders();
            return SendContractCardWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>发送合同相关卡片</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// SendContractCardRequest
        /// </param>
        /// 
        /// <returns>
        /// SendContractCardResponse
        /// </returns>
        public async Task<SendContractCardResponse> SendContractCardAsync(SendContractCardRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            SendContractCardHeaders headers = new SendContractCardHeaders();
            return await SendContractCardWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>同步签署事件</para>
        /// </summary>
        /// 
        /// <param name="tmpReq">
        /// SyncSignEventRequest
        /// </param>
        /// <param name="headers">
        /// SyncSignEventHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// SyncSignEventResponse
        /// </returns>
        public SyncSignEventResponse SyncSignEventWithOptions(SyncSignEventRequest tmpReq, SyncSignEventHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(tmpReq);
            SyncSignEventShrinkRequest request = new SyncSignEventShrinkRequest();
            AlibabaCloud.OpenApiUtil.Client.Convert(tmpReq, request);
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(tmpReq.ExtInfo))
            {
                request.ExtInfoShrink = AlibabaCloud.OpenApiUtil.Client.ArrayToStringWithSpecifiedStyle(tmpReq.ExtInfo, "extInfo", "json");
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(tmpReq.SealType))
            {
                request.SealTypeShrink = AlibabaCloud.OpenApiUtil.Client.ArrayToStringWithSpecifiedStyle(tmpReq.SealType, "sealType", "json");
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(tmpReq.SignFileList))
            {
                request.SignFileListShrink = AlibabaCloud.OpenApiUtil.Client.ArrayToStringWithSpecifiedStyle(tmpReq.SignFileList, "signFileList", "json");
            }
            Dictionary<string, object> query = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractBizId))
            {
                query["contractBizId"] = request.ContractBizId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                query["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ExtInfoShrink))
            {
                query["extInfo"] = request.ExtInfoShrink;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SealTypeShrink))
            {
                query["sealType"] = request.SealTypeShrink;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SignDate))
            {
                query["signDate"] = request.SignDate;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SignFileListShrink))
            {
                query["signFileList"] = request.SignFileListShrink;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.StaffId))
            {
                query["staffId"] = request.StaffId;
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
                Action = "SyncSignEvent",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/syncSignEvent",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<SyncSignEventResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>同步签署事件</para>
        /// </summary>
        /// 
        /// <param name="tmpReq">
        /// SyncSignEventRequest
        /// </param>
        /// <param name="headers">
        /// SyncSignEventHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// SyncSignEventResponse
        /// </returns>
        public async Task<SyncSignEventResponse> SyncSignEventWithOptionsAsync(SyncSignEventRequest tmpReq, SyncSignEventHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(tmpReq);
            SyncSignEventShrinkRequest request = new SyncSignEventShrinkRequest();
            AlibabaCloud.OpenApiUtil.Client.Convert(tmpReq, request);
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(tmpReq.ExtInfo))
            {
                request.ExtInfoShrink = AlibabaCloud.OpenApiUtil.Client.ArrayToStringWithSpecifiedStyle(tmpReq.ExtInfo, "extInfo", "json");
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(tmpReq.SealType))
            {
                request.SealTypeShrink = AlibabaCloud.OpenApiUtil.Client.ArrayToStringWithSpecifiedStyle(tmpReq.SealType, "sealType", "json");
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(tmpReq.SignFileList))
            {
                request.SignFileListShrink = AlibabaCloud.OpenApiUtil.Client.ArrayToStringWithSpecifiedStyle(tmpReq.SignFileList, "signFileList", "json");
            }
            Dictionary<string, object> query = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ContractBizId))
            {
                query["contractBizId"] = request.ContractBizId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                query["corpId"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.ExtInfoShrink))
            {
                query["extInfo"] = request.ExtInfoShrink;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SealTypeShrink))
            {
                query["sealType"] = request.SealTypeShrink;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SignDate))
            {
                query["signDate"] = request.SignDate;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SignFileListShrink))
            {
                query["signFileList"] = request.SignFileListShrink;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.StaffId))
            {
                query["staffId"] = request.StaffId;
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
                Action = "SyncSignEvent",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/syncSignEvent",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<SyncSignEventResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>同步签署事件</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// SyncSignEventRequest
        /// </param>
        /// 
        /// <returns>
        /// SyncSignEventResponse
        /// </returns>
        public SyncSignEventResponse SyncSignEvent(SyncSignEventRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            SyncSignEventHeaders headers = new SyncSignEventHeaders();
            return SyncSignEventWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>同步签署事件</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// SyncSignEventRequest
        /// </param>
        /// 
        /// <returns>
        /// SyncSignEventResponse
        /// </returns>
        public async Task<SyncSignEventResponse> SyncSignEventAsync(SyncSignEventRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            SyncSignEventHeaders headers = new SyncSignEventHeaders();
            return await SyncSignEventWithOptionsAsync(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>修改更新审查清单里的自定义规则</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// UpdateChecklistRuleRequest
        /// </param>
        /// <param name="headers">
        /// UpdateChecklistRuleHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// UpdateChecklistRuleResponse
        /// </returns>
        public UpdateChecklistRuleResponse UpdateChecklistRuleWithOptions(string checklistId, string ruleId, UpdateChecklistRuleRequest request, UpdateChecklistRuleHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corp_id"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Description))
            {
                body["description"] = request.Description;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Name))
            {
                body["name"] = request.Name;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RiskLevel))
            {
                body["risk_level"] = request.RiskLevel;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Standpoint))
            {
                body["standpoint"] = request.Standpoint;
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
                Action = "UpdateChecklistRule",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/api/review-rules/checklists/" + checklistId + "/rules/" + ruleId,
                Method = "PUT",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<UpdateChecklistRuleResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>修改更新审查清单里的自定义规则</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// UpdateChecklistRuleRequest
        /// </param>
        /// <param name="headers">
        /// UpdateChecklistRuleHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// UpdateChecklistRuleResponse
        /// </returns>
        public async Task<UpdateChecklistRuleResponse> UpdateChecklistRuleWithOptionsAsync(string checklistId, string ruleId, UpdateChecklistRuleRequest request, UpdateChecklistRuleHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corp_id"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Description))
            {
                body["description"] = request.Description;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Name))
            {
                body["name"] = request.Name;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RiskLevel))
            {
                body["risk_level"] = request.RiskLevel;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Standpoint))
            {
                body["standpoint"] = request.Standpoint;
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
                Action = "UpdateChecklistRule",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/api/review-rules/checklists/" + checklistId + "/rules/" + ruleId,
                Method = "PUT",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<UpdateChecklistRuleResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>修改更新审查清单里的自定义规则</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// UpdateChecklistRuleRequest
        /// </param>
        /// 
        /// <returns>
        /// UpdateChecklistRuleResponse
        /// </returns>
        public UpdateChecklistRuleResponse UpdateChecklistRule(string checklistId, string ruleId, UpdateChecklistRuleRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            UpdateChecklistRuleHeaders headers = new UpdateChecklistRuleHeaders();
            return UpdateChecklistRuleWithOptions(checklistId, ruleId, request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>修改更新审查清单里的自定义规则</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// UpdateChecklistRuleRequest
        /// </param>
        /// 
        /// <returns>
        /// UpdateChecklistRuleResponse
        /// </returns>
        public async Task<UpdateChecklistRuleResponse> UpdateChecklistRuleAsync(string checklistId, string ruleId, UpdateChecklistRuleRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            UpdateChecklistRuleHeaders headers = new UpdateChecklistRuleHeaders();
            return await UpdateChecklistRuleWithOptionsAsync(checklistId, ruleId, request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>更新修改自定义审查清单</para>
        /// </summary>
        /// 
        /// <param name="tmpReq">
        /// UpdateReviewChecklistRequest
        /// </param>
        /// <param name="headers">
        /// UpdateReviewChecklistHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// UpdateReviewChecklistResponse
        /// </returns>
        public UpdateReviewChecklistResponse UpdateReviewChecklistWithOptions(string checklistId, UpdateReviewChecklistRequest tmpReq, UpdateReviewChecklistHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(tmpReq);
            UpdateReviewChecklistShrinkRequest request = new UpdateReviewChecklistShrinkRequest();
            AlibabaCloud.OpenApiUtil.Client.Convert(tmpReq, request);
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(tmpReq.Rules))
            {
                request.RulesShrink = AlibabaCloud.OpenApiUtil.Client.ArrayToStringWithSpecifiedStyle(tmpReq.Rules, "rules", "json");
            }
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corp_id"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Name))
            {
                body["name"] = request.Name;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RulesShrink))
            {
                body["rules"] = request.RulesShrink;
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
                Action = "UpdateReviewChecklist",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/api/review-rules/checklists/" + checklistId,
                Method = "PUT",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<UpdateReviewChecklistResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>更新修改自定义审查清单</para>
        /// </summary>
        /// 
        /// <param name="tmpReq">
        /// UpdateReviewChecklistRequest
        /// </param>
        /// <param name="headers">
        /// UpdateReviewChecklistHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// UpdateReviewChecklistResponse
        /// </returns>
        public async Task<UpdateReviewChecklistResponse> UpdateReviewChecklistWithOptionsAsync(string checklistId, UpdateReviewChecklistRequest tmpReq, UpdateReviewChecklistHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(tmpReq);
            UpdateReviewChecklistShrinkRequest request = new UpdateReviewChecklistShrinkRequest();
            AlibabaCloud.OpenApiUtil.Client.Convert(tmpReq, request);
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(tmpReq.Rules))
            {
                request.RulesShrink = AlibabaCloud.OpenApiUtil.Client.ArrayToStringWithSpecifiedStyle(tmpReq.Rules, "rules", "json");
            }
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.CorpId))
            {
                body["corp_id"] = request.CorpId;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Name))
            {
                body["name"] = request.Name;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.RulesShrink))
            {
                body["rules"] = request.RulesShrink;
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
                Action = "UpdateReviewChecklist",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/api/review-rules/checklists/" + checklistId,
                Method = "PUT",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<UpdateReviewChecklistResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>更新修改自定义审查清单</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// UpdateReviewChecklistRequest
        /// </param>
        /// 
        /// <returns>
        /// UpdateReviewChecklistResponse
        /// </returns>
        public UpdateReviewChecklistResponse UpdateReviewChecklist(string checklistId, UpdateReviewChecklistRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            UpdateReviewChecklistHeaders headers = new UpdateReviewChecklistHeaders();
            return UpdateReviewChecklistWithOptions(checklistId, request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>更新修改自定义审查清单</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// UpdateReviewChecklistRequest
        /// </param>
        /// 
        /// <returns>
        /// UpdateReviewChecklistResponse
        /// </returns>
        public async Task<UpdateReviewChecklistResponse> UpdateReviewChecklistAsync(string checklistId, UpdateReviewChecklistRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            UpdateReviewChecklistHeaders headers = new UpdateReviewChecklistHeaders();
            return await UpdateReviewChecklistWithOptionsAsync(checklistId, request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>用户上传合同文件，发起解析</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// UploadContractReviewByUrlRequest
        /// </param>
        /// <param name="headers">
        /// UploadContractReviewByUrlHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// UploadContractReviewByUrlResponse
        /// </returns>
        public UploadContractReviewByUrlResponse UploadContractReviewByUrlWithOptions(UploadContractReviewByUrlRequest request, UploadContractReviewByUrlHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileUrl))
            {
                body["file_url"] = request.FileUrl;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Filename))
            {
                body["filename"] = request.Filename;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SessionId))
            {
                body["session_id"] = request.SessionId;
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
                Action = "UploadContractReviewByUrl",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/api/review/upload-by-url",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<UploadContractReviewByUrlResponse>(Execute(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>用户上传合同文件，发起解析</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// UploadContractReviewByUrlRequest
        /// </param>
        /// <param name="headers">
        /// UploadContractReviewByUrlHeaders
        /// </param>
        /// <param name="runtime">
        /// runtime options for this request RuntimeOptions
        /// </param>
        /// 
        /// <returns>
        /// UploadContractReviewByUrlResponse
        /// </returns>
        public async Task<UploadContractReviewByUrlResponse> UploadContractReviewByUrlWithOptionsAsync(UploadContractReviewByUrlRequest request, UploadContractReviewByUrlHeaders headers, AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime)
        {
            AlibabaCloud.TeaUtil.Common.ValidateModel(request);
            Dictionary<string, object> body = new Dictionary<string, object>(){};
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.FileUrl))
            {
                body["file_url"] = request.FileUrl;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.Filename))
            {
                body["filename"] = request.Filename;
            }
            if (!AlibabaCloud.TeaUtil.Common.IsUnset(request.SessionId))
            {
                body["session_id"] = request.SessionId;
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
                Action = "UploadContractReviewByUrl",
                Version = "contract_1.0",
                Protocol = "HTTP",
                Pathname = "/v1.0/contract/api/review/upload-by-url",
                Method = "POST",
                AuthType = "AK",
                Style = "ROA",
                ReqBodyType = "none",
                BodyType = "json",
            };
            return TeaModel.ToObject<UploadContractReviewByUrlResponse>(await ExecuteAsync(params_, req, runtime));
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>用户上传合同文件，发起解析</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// UploadContractReviewByUrlRequest
        /// </param>
        /// 
        /// <returns>
        /// UploadContractReviewByUrlResponse
        /// </returns>
        public UploadContractReviewByUrlResponse UploadContractReviewByUrl(UploadContractReviewByUrlRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            UploadContractReviewByUrlHeaders headers = new UploadContractReviewByUrlHeaders();
            return UploadContractReviewByUrlWithOptions(request, headers, runtime);
        }

        /// <term><b>Summary:</b></term>
        /// <summary>
        /// <para>用户上传合同文件，发起解析</para>
        /// </summary>
        /// 
        /// <param name="request">
        /// UploadContractReviewByUrlRequest
        /// </param>
        /// 
        /// <returns>
        /// UploadContractReviewByUrlResponse
        /// </returns>
        public async Task<UploadContractReviewByUrlResponse> UploadContractReviewByUrlAsync(UploadContractReviewByUrlRequest request)
        {
            AlibabaCloud.TeaUtil.Models.RuntimeOptions runtime = new AlibabaCloud.TeaUtil.Models.RuntimeOptions();
            UploadContractReviewByUrlHeaders headers = new UploadContractReviewByUrlHeaders();
            return await UploadContractReviewByUrlWithOptionsAsync(request, headers, runtime);
        }

    }
}
