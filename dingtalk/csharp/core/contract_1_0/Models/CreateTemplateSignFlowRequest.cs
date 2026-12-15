// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkcontract_1_0.Models
{
    public class CreateTemplateSignFlowRequest : TeaModel {
        /// <summary>
        /// <para>组织内唯一的业务流程幂等键。</para>
        /// <para>This parameter is required.</para>
        /// </summary>
        [NameInMap("bizFlowId")]
        [Validation(Required=false)]
        public string BizFlowId { get; set; }

        /// <summary>
        /// <para>企业ID（非必填，未传时从系统参数 orgId 转换获取）</para>
        /// </summary>
        [NameInMap("corpId")]
        [Validation(Required=false)]
        public string CorpId { get; set; }

        /// <summary>
        /// <para>按 fillerId 分配动态填写方；固定填写方和发起人本人不允许通过该参数替换身份。</para>
        /// </summary>
        [NameInMap("fillerAssignments")]
        [Validation(Required=false)]
        public List<CreateTemplateSignFlowRequestFillerAssignments> FillerAssignments { get; set; }
        public class CreateTemplateSignFlowRequestFillerAssignments : TeaModel {
            /// <summary>
            /// <para>调用方填写任务业务 ID。</para>
            /// </summary>
            [NameInMap("bizFillTaskId")]
            [Validation(Required=false)]
            public string BizFillTaskId { get; set; }

            /// <summary>
            /// <para>模板填写方 ID。</para>
            /// </summary>
            [NameInMap("fillerId")]
            [Validation(Required=false)]
            public string FillerId { get; set; }

            /// <summary>
            /// <para>动态填写方未跳过时必填；预填覆盖该方全部必填控件并跳过时可省略，但仍需 fillerId。</para>
            /// </summary>
            [NameInMap("fillerInfo")]
            [Validation(Required=false)]
            public CreateTemplateSignFlowRequestFillerAssignmentsFillerInfo FillerInfo { get; set; }
            public class CreateTemplateSignFlowRequestFillerAssignmentsFillerInfo : TeaModel {
                /// <summary>
                /// <para>个人手机号（条件必填）</para>
                /// </summary>
                [NameInMap("psnMobile")]
                [Validation(Required=false)]
                public string PsnMobile { get; set; }

                /// <summary>
                /// <para>个人姓名（条件必填）</para>
                /// </summary>
                [NameInMap("psnName")]
                [Validation(Required=false)]
                public string PsnName { get; set; }

                /// <summary>
                /// <para>经办人/个人的 OA 员工 UserID（条件必填，与 psnMobile + psnName 二选一）</para>
                /// </summary>
                [NameInMap("userId")]
                [Validation(Required=false)]
                public string UserId { get; set; }

            }

        }

        /// <summary>
        /// <para>普通控件预填。某填写方有任意预填时必须显式覆盖该方全部必填控件，其任务记为 SKIPPED；不支持表格组。</para>
        /// </summary>
        [NameInMap("prefillData")]
        [Validation(Required=false)]
        public List<CreateTemplateSignFlowRequestPrefillData> PrefillData { get; set; }
        public class CreateTemplateSignFlowRequestPrefillData : TeaModel {
            /// <summary>
            /// <para>普通控件预填值。</para>
            /// </summary>
            [NameInMap("components")]
            [Validation(Required=false)]
            public List<CreateTemplateSignFlowRequestPrefillDataComponents> Components { get; set; }
            public class CreateTemplateSignFlowRequestPrefillDataComponents : TeaModel {
                /// <summary>
                /// <para>当前发布版本的控件 ID。</para>
                /// </summary>
                [NameInMap("componentId")]
                [Validation(Required=false)]
                public string ComponentId { get; set; }

                /// <summary>
                /// <para>本注册 schema 统一使用字符串：TEXT/IMAGE 传字符串，NUMBER 传十进制字符串（如 123.45），DATE 传 yyyy-MM-dd；禁止 null、对象和数组。后端 Object 字段同时支持 NUMBER 的 JSON 数字，若需在网关保留该形式，应先确认注册平台的联合类型配置。</para>
                /// </summary>
                [NameInMap("value")]
                [Validation(Required=false)]
                public string Value { get; set; }

            }

            /// <summary>
            /// <para>当前发布版本引用的文件模板 ID。</para>
            /// </summary>
            [NameInMap("fileTemplateId")]
            [Validation(Required=false)]
            public string FileTemplateId { get; set; }

        }

        /// <summary>
        /// <para>请求ID（非必填，用于链路追踪。未传时由服务端自动生成）</para>
        /// </summary>
        [NameInMap("requestId")]
        [Validation(Required=false)]
        public string RequestId { get; set; }

        /// <summary>
        /// <para>名称规则为 SPECIFIED_AT_USE 时必须传入名称。</para>
        /// </summary>
        [NameInMap("signFlowConfig")]
        [Validation(Required=false)]
        public CreateTemplateSignFlowRequestSignFlowConfig SignFlowConfig { get; set; }
        public class CreateTemplateSignFlowRequestSignFlowConfig : TeaModel {
            /// <summary>
            /// <para>兼容字段，本接口忽略；填写任务全部完成或跳过后异步启动签署。</para>
            /// </summary>
            [NameInMap("autoStart")]
            [Validation(Required=false)]
            public bool? AutoStart { get; set; }

            /// <summary>
            /// <para>兼容字段，本接口忽略；签署顺序继承模板配置。</para>
            /// </summary>
            [NameInMap("isOrderedSign")]
            [Validation(Required=false)]
            public bool? IsOrderedSign { get; set; }

            /// <summary>
            /// <para>仅当模板名称规则为 SPECIFIED_AT_USE 时必填，最多 512 字符；PRESET_PATTERN 时忽略该字段。</para>
            /// </summary>
            [NameInMap("signFlowName")]
            [Validation(Required=false)]
            public string SignFlowName { get; set; }

        }

        /// <summary>
        /// <para>实际发起人。</para>
        /// <para>This parameter is required.</para>
        /// </summary>
        [NameInMap("signFlowInitiator")]
        [Validation(Required=false)]
        public CreateTemplateSignFlowRequestSignFlowInitiator SignFlowInitiator { get; set; }
        public class CreateTemplateSignFlowRequestSignFlowInitiator : TeaModel {
            /// <summary>
            /// <para>可选；传入时必须与模板所属主体 ID 一致。</para>
            /// </summary>
            [NameInMap("companyId")]
            [Validation(Required=false)]
            public string CompanyId { get; set; }

            /// <summary>
            /// <para>可选；传入时必须与模板所属主体名称一致。</para>
            /// </summary>
            [NameInMap("orgName")]
            [Validation(Required=false)]
            public string OrgName { get; set; }

            /// <summary>
            /// <para>经办人/个人发起方的 OA 员工 UserID（必填）</para>
            /// <para>This parameter is required.</para>
            /// </summary>
            [NameInMap("userId")]
            [Validation(Required=false)]
            public string UserId { get; set; }

        }

        /// <summary>
        /// <para>按 signerId 分配动态签署方；固定签署方身份继承模板。</para>
        /// </summary>
        [NameInMap("signerAssignments")]
        [Validation(Required=false)]
        public List<CreateTemplateSignFlowRequestSignerAssignments> SignerAssignments { get; set; }
        public class CreateTemplateSignFlowRequestSignerAssignments : TeaModel {
            /// <summary>
            /// <para>调用方签署任务业务 ID。</para>
            /// </summary>
            [NameInMap("bizTaskId")]
            [Validation(Required=false)]
            public string BizTaskId { get; set; }

            /// <summary>
            /// <para>动态企业签署方必填 orgName；可选 companyId 必须与 orgName 匹配。</para>
            /// </summary>
            [NameInMap("orgInfo")]
            [Validation(Required=false)]
            public CreateTemplateSignFlowRequestSignerAssignmentsOrgInfo OrgInfo { get; set; }
            public class CreateTemplateSignFlowRequestSignerAssignmentsOrgInfo : TeaModel {
                /// <summary>
                /// <para>企业ID（详情返回，创建时非必填）</para>
                /// </summary>
                [NameInMap("companyId")]
                [Validation(Required=false)]
                public string CompanyId { get; set; }

                /// <summary>
                /// <para>企业名称（条件必填）</para>
                /// </summary>
                [NameInMap("orgName")]
                [Validation(Required=false)]
                public string OrgName { get; set; }

            }

            /// <summary>
            /// <para>模板签署方 ID。</para>
            /// </summary>
            [NameInMap("signerId")]
            [Validation(Required=false)]
            public string SignerId { get; set; }

            /// <summary>
            /// <para>动态签署方必填；OA userId 与 psnMobile + psnName 二选一。</para>
            /// </summary>
            [NameInMap("signerInfo")]
            [Validation(Required=false)]
            public CreateTemplateSignFlowRequestSignerAssignmentsSignerInfo SignerInfo { get; set; }
            public class CreateTemplateSignFlowRequestSignerAssignmentsSignerInfo : TeaModel {
                /// <summary>
                /// <para>个人手机号（条件必填）</para>
                /// </summary>
                [NameInMap("psnMobile")]
                [Validation(Required=false)]
                public string PsnMobile { get; set; }

                /// <summary>
                /// <para>个人姓名（条件必填）</para>
                /// </summary>
                [NameInMap("psnName")]
                [Validation(Required=false)]
                public string PsnName { get; set; }

                /// <summary>
                /// <para>经办人/个人的 OA 员工 UserID（条件必填，与 psnMobile + psnName 二选一）</para>
                /// </summary>
                [NameInMap("userId")]
                [Validation(Required=false)]
                public string UserId { get; set; }

            }

        }

        /// <summary>
        /// <para>模板 ID。</para>
        /// <para>This parameter is required.</para>
        /// </summary>
        [NameInMap("templateId")]
        [Validation(Required=false)]
        public string TemplateId { get; set; }

        /// <summary>
        /// <para>操作人userId（非必填，用于日志追踪）</para>
        /// </summary>
        [NameInMap("userId")]
        [Validation(Required=false)]
        public string UserId { get; set; }

        /// <summary>
        /// <para>调用方读取到的当前发布版本 ID。</para>
        /// <para>This parameter is required.</para>
        /// </summary>
        [NameInMap("versionId")]
        [Validation(Required=false)]
        public string VersionId { get; set; }

    }

}
