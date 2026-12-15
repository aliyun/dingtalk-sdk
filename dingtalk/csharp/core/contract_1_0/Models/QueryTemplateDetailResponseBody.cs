// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkcontract_1_0.Models
{
    public class QueryTemplateDetailResponseBody : TeaModel {
        [NameInMap("result")]
        [Validation(Required=false)]
        public QueryTemplateDetailResponseBodyResult Result { get; set; }
        public class QueryTemplateDetailResponseBodyResult : TeaModel {
            [NameInMap("data")]
            [Validation(Required=false)]
            public QueryTemplateDetailResponseBodyResultData Data { get; set; }
            public class QueryTemplateDetailResponseBodyResultData : TeaModel {
                /// <summary>
                /// <para>模板所属主体 ID。</para>
                /// </summary>
                [NameInMap("companyId")]
                [Validation(Required=false)]
                public string CompanyId { get; set; }

                /// <summary>
                /// <para>模板所属主体名称。</para>
                /// </summary>
                [NameInMap("companyName")]
                [Validation(Required=false)]
                public string CompanyName { get; set; }

                /// <summary>
                /// <para>合同名称规则。</para>
                /// </summary>
                [NameInMap("contractNameRule")]
                [Validation(Required=false)]
                public QueryTemplateDetailResponseBodyResultDataContractNameRule ContractNameRule { get; set; }
                public class QueryTemplateDetailResponseBodyResultDataContractNameRule : TeaModel {
                    /// <summary>
                    /// <para>可选规则说明；当前实现不返回内部表达式，该字段通常为空。</para>
                    /// </summary>
                    [NameInMap("pattern")]
                    [Validation(Required=false)]
                    public string Pattern { get; set; }

                    /// <summary>
                    /// <para>SPECIFIED_AT_USE / PRESET_PATTERN。</para>
                    /// </summary>
                    [NameInMap("type")]
                    [Validation(Required=false)]
                    public string Type { get; set; }

                }

                /// <summary>
                /// <para>专属外部数据源类型，无时为空。</para>
                /// </summary>
                [NameInMap("externalDataSourceType")]
                [Validation(Required=false)]
                public string ExternalDataSourceType { get; set; }

                /// <summary>
                /// <para>实际文件来源类型。</para>
                /// </summary>
                [NameInMap("fileSourceType")]
                [Validation(Required=false)]
                public string FileSourceType { get; set; }

                /// <summary>
                /// <para>文件和普通控件。</para>
                /// </summary>
                [NameInMap("files")]
                [Validation(Required=false)]
                public List<QueryTemplateDetailResponseBodyResultDataFiles> Files { get; set; }
                public class QueryTemplateDetailResponseBodyResultDataFiles : TeaModel {
                    /// <summary>
                    /// <para>可通过接口预填的普通控件。</para>
                    /// </summary>
                    [NameInMap("components")]
                    [Validation(Required=false)]
                    public List<QueryTemplateDetailResponseBodyResultDataFilesComponents> Components { get; set; }
                    public class QueryTemplateDetailResponseBodyResultDataFilesComponents : TeaModel {
                        /// <summary>
                        /// <para>模板控件 ID。</para>
                        /// </summary>
                        [NameInMap("componentId")]
                        [Validation(Required=false)]
                        public string ComponentId { get; set; }

                        /// <summary>
                        /// <para>控件名称。</para>
                        /// </summary>
                        [NameInMap("componentName")]
                        [Validation(Required=false)]
                        public string ComponentName { get; set; }

                        /// <summary>
                        /// <para>模板实际控件类型。</para>
                        /// </summary>
                        [NameInMap("componentType")]
                        [Validation(Required=false)]
                        public string ComponentType { get; set; }

                        /// <summary>
                        /// <para>模板默认值。</para>
                        /// </summary>
                        [NameInMap("defaultValue")]
                        [Validation(Required=false)]
                        public string DefaultValue { get; set; }

                        /// <summary>
                        /// <para>负责该控件的填写方。</para>
                        /// </summary>
                        [NameInMap("fillerId")]
                        [Validation(Required=false)]
                        public string FillerId { get; set; }

                        /// <summary>
                        /// <para>是否必填。</para>
                        /// </summary>
                        [NameInMap("required")]
                        [Validation(Required=false)]
                        public bool? Required { get; set; }

                    }

                    /// <summary>
                    /// <para>不含扩展名的文件名称。</para>
                    /// </summary>
                    [NameInMap("fileName")]
                    [Validation(Required=false)]
                    public string FileName { get; set; }

                    /// <summary>
                    /// <para>文件模板 ID。</para>
                    /// </summary>
                    [NameInMap("fileTemplateId")]
                    [Validation(Required=false)]
                    public string FileTemplateId { get; set; }

                }

                /// <summary>
                /// <para>填写方定义。</para>
                /// </summary>
                [NameInMap("fillers")]
                [Validation(Required=false)]
                public List<QueryTemplateDetailResponseBodyResultDataFillers> Fillers { get; set; }
                public class QueryTemplateDetailResponseBodyResultDataFillers : TeaModel {
                    /// <summary>
                    /// <para>负责的普通控件总数。</para>
                    /// </summary>
                    [NameInMap("componentCount")]
                    [Validation(Required=false)]
                    public int? ComponentCount { get; set; }

                    /// <summary>
                    /// <para>填写顺序。</para>
                    /// </summary>
                    [NameInMap("fillOrder")]
                    [Validation(Required=false)]
                    public int? FillOrder { get; set; }

                    /// <summary>
                    /// <para>填写方 ID。</para>
                    /// </summary>
                    [NameInMap("fillerId")]
                    [Validation(Required=false)]
                    public string FillerId { get; set; }

                    /// <summary>
                    /// <para>填写方类型；历史固定类型统一返回 FIXED_FILLER。</para>
                    /// </summary>
                    [NameInMap("fillerType")]
                    [Validation(Required=false)]
                    public string FillerType { get; set; }

                }

                /// <summary>
                /// <para>当前发布版本发布时间，毫秒。</para>
                /// </summary>
                [NameInMap("publishedTime")]
                [Validation(Required=false)]
                public long? PublishedTime { get; set; }

                /// <summary>
                /// <para>签署方定义。</para>
                /// </summary>
                [NameInMap("signers")]
                [Validation(Required=false)]
                public List<QueryTemplateDetailResponseBodyResultDataSigners> Signers { get; set; }
                public class QueryTemplateDetailResponseBodyResultDataSigners : TeaModel {
                    /// <summary>
                    /// <para>模板允许的企业印章类型。</para>
                    /// </summary>
                    [NameInMap("availableOrgSealTypes")]
                    [Validation(Required=false)]
                    public List<string> AvailableOrgSealTypes { get; set; }

                    /// <summary>
                    /// <para>模板允许的个人签名类型。</para>
                    /// </summary>
                    [NameInMap("availablePsnSealTypes")]
                    [Validation(Required=false)]
                    public List<string> AvailablePsnSealTypes { get; set; }

                    /// <summary>
                    /// <para>固定企业信息。</para>
                    /// </summary>
                    [NameInMap("orgInfo")]
                    [Validation(Required=false)]
                    public QueryTemplateDetailResponseBodyResultDataSignersOrgInfo OrgInfo { get; set; }
                    public class QueryTemplateDetailResponseBodyResultDataSignersOrgInfo : TeaModel {
                        /// <summary>
                        /// <para>固定企业签署方主体 ID，可为空。</para>
                        /// </summary>
                        [NameInMap("companyId")]
                        [Validation(Required=false)]
                        public string CompanyId { get; set; }

                        /// <summary>
                        /// <para>固定企业签署方名称。</para>
                        /// </summary>
                        [NameInMap("orgName")]
                        [Validation(Required=false)]
                        public string OrgName { get; set; }

                    }

                    /// <summary>
                    /// <para>签署顺序。</para>
                    /// </summary>
                    [NameInMap("signOrder")]
                    [Validation(Required=false)]
                    public int? SignOrder { get; set; }

                    /// <summary>
                    /// <para>FIXED_SIGNER / SPECIFIED_AT_USE。</para>
                    /// </summary>
                    [NameInMap("signerConfigType")]
                    [Validation(Required=false)]
                    public string SignerConfigType { get; set; }

                    /// <summary>
                    /// <para>签署方 ID。</para>
                    /// </summary>
                    [NameInMap("signerId")]
                    [Validation(Required=false)]
                    public string SignerId { get; set; }

                    /// <summary>
                    /// <para>固定个人或经办人信息，手机号脱敏。</para>
                    /// </summary>
                    [NameInMap("signerInfo")]
                    [Validation(Required=false)]
                    public QueryTemplateDetailResponseBodyResultDataSignersSignerInfo SignerInfo { get; set; }
                    public class QueryTemplateDetailResponseBodyResultDataSignersSignerInfo : TeaModel {
                        /// <summary>
                        /// <para>固定签署人或经办人的脱敏手机号。</para>
                        /// </summary>
                        [NameInMap("psnMobile")]
                        [Validation(Required=false)]
                        public string PsnMobile { get; set; }

                        /// <summary>
                        /// <para>固定签署人或经办人的姓名。</para>
                        /// </summary>
                        [NameInMap("psnName")]
                        [Validation(Required=false)]
                        public string PsnName { get; set; }

                        /// <summary>
                        /// <para>OA 员工 userId，未提供时为空。</para>
                        /// </summary>
                        [NameInMap("userId")]
                        [Validation(Required=false)]
                        public string UserId { get; set; }

                    }

                    /// <summary>
                    /// <para>PERSONAL / ORGANIZATION。</para>
                    /// </summary>
                    [NameInMap("signerType")]
                    [Validation(Required=false)]
                    public string SignerType { get; set; }

                }

                /// <summary>
                /// <para>模板 ID。</para>
                /// </summary>
                [NameInMap("templateId")]
                [Validation(Required=false)]
                public string TemplateId { get; set; }

                /// <summary>
                /// <para>模板名称。</para>
                /// </summary>
                [NameInMap("templateName")]
                [Validation(Required=false)]
                public string TemplateName { get; set; }

                /// <summary>
                /// <para>模板实际状态。</para>
                /// </summary>
                [NameInMap("templateStatus")]
                [Validation(Required=false)]
                public string TemplateStatus { get; set; }

                /// <summary>
                /// <para>当前发布版本 ID，无发布版本时为空。</para>
                /// </summary>
                [NameInMap("versionId")]
                [Validation(Required=false)]
                public string VersionId { get; set; }

            }

            [NameInMap("requestId")]
            [Validation(Required=false)]
            public string RequestId { get; set; }

        }

        [NameInMap("success")]
        [Validation(Required=false)]
        public bool? Success { get; set; }

    }

}
