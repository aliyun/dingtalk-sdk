// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkcontract_1_0.Models
{
    public class CreateTemplateSignFlowResponseBody : TeaModel {
        [NameInMap("result")]
        [Validation(Required=false)]
        public CreateTemplateSignFlowResponseBodyResult Result { get; set; }
        public class CreateTemplateSignFlowResponseBodyResult : TeaModel {
            [NameInMap("data")]
            [Validation(Required=false)]
            public CreateTemplateSignFlowResponseBodyResultData Data { get; set; }
            public class CreateTemplateSignFlowResponseBodyResultData : TeaModel {
                /// <summary>
                /// <para>调用方业务流程 ID。</para>
                /// </summary>
                [NameInMap("bizFlowId")]
                [Validation(Required=false)]
                public string BizFlowId { get; set; }

                /// <summary>
                /// <para>模板所属主体 ID。</para>
                /// </summary>
                [NameInMap("companyId")]
                [Validation(Required=false)]
                public string CompanyId { get; set; }

                /// <summary>
                /// <para>流程创建时间，毫秒。</para>
                /// </summary>
                [NameInMap("createTime")]
                [Validation(Required=false)]
                public long? CreateTime { get; set; }

                /// <summary>
                /// <para>签署流程 ID。</para>
                /// </summary>
                [NameInMap("signFlowId")]
                [Validation(Required=false)]
                public string SignFlowId { get; set; }

                /// <summary>
                /// <para>首次创建固定返回 filling；相同 bizFlowId 重试时返回已有流程的当前状态。</para>
                /// </summary>
                [NameInMap("signFlowStatus")]
                [Validation(Required=false)]
                public string SignFlowStatus { get; set; }

                /// <summary>
                /// <para>模板 ID。</para>
                /// </summary>
                [NameInMap("templateId")]
                [Validation(Required=false)]
                public string TemplateId { get; set; }

                /// <summary>
                /// <para>实际使用版本 ID。</para>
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
