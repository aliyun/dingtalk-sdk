// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkcontract_1_0.Models
{
    public class QueryTemplatesResponseBody : TeaModel {
        [NameInMap("result")]
        [Validation(Required=false)]
        public QueryTemplatesResponseBodyResult Result { get; set; }
        public class QueryTemplatesResponseBodyResult : TeaModel {
            [NameInMap("data")]
            [Validation(Required=false)]
            public QueryTemplatesResponseBodyResultData Data { get; set; }
            public class QueryTemplatesResponseBodyResultData : TeaModel {
                /// <summary>
                /// <para>模板列表。</para>
                /// </summary>
                [NameInMap("list")]
                [Validation(Required=false)]
                public List<QueryTemplatesResponseBodyResultDataList> List { get; set; }
                public class QueryTemplatesResponseBodyResultDataList : TeaModel {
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

                /// <summary>
                /// <para>当前页码。</para>
                /// </summary>
                [NameInMap("pageNumber")]
                [Validation(Required=false)]
                public int? PageNumber { get; set; }

                /// <summary>
                /// <para>每页数量。</para>
                /// </summary>
                [NameInMap("pageSize")]
                [Validation(Required=false)]
                public int? PageSize { get; set; }

                /// <summary>
                /// <para>满足查询条件的总数。</para>
                /// </summary>
                [NameInMap("total")]
                [Validation(Required=false)]
                public long? Total { get; set; }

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
