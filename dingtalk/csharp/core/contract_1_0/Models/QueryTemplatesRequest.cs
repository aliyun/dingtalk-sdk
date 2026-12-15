// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkcontract_1_0.Models
{
    public class QueryTemplatesRequest : TeaModel {
        /// <summary>
        /// <para>按模板主体 ID 筛选。</para>
        /// </summary>
        [NameInMap("companyId")]
        [Validation(Required=false)]
        public string CompanyId { get; set; }

        /// <summary>
        /// <para>按模板主体名称精确筛选。</para>
        /// </summary>
        [NameInMap("companyName")]
        [Validation(Required=false)]
        public string CompanyName { get; set; }

        /// <summary>
        /// <para>企业ID（非必填，未传时从系统参数 orgId 转换获取）</para>
        /// </summary>
        [NameInMap("corpId")]
        [Validation(Required=false)]
        public string CorpId { get; set; }

        /// <summary>
        /// <para>页码，默认 1。</para>
        /// </summary>
        [NameInMap("pageNumber")]
        [Validation(Required=false)]
        public int? PageNumber { get; set; }

        /// <summary>
        /// <para>每页数量，默认 20，范围 1 至 100。</para>
        /// </summary>
        [NameInMap("pageSize")]
        [Validation(Required=false)]
        public int? PageSize { get; set; }

        /// <summary>
        /// <para>请求ID（非必填，用于链路追踪。未传时由服务端自动生成）</para>
        /// </summary>
        [NameInMap("requestId")]
        [Validation(Required=false)]
        public string RequestId { get; set; }

        /// <summary>
        /// <para>可选，按该 OA 员工 userId 对应人员的模板可见范围筛选；不传时不按人员筛选。</para>
        /// </summary>
        [NameInMap("userId")]
        [Validation(Required=false)]
        public string UserId { get; set; }

    }

}
