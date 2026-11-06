// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkdvi_1_0.Models
{
    public class PageKanjianRecordAnalysisRequest : TeaModel {
        /// <summary>
        /// <b>Example:</b>
        /// <para>cGc6bzE</para>
        /// </summary>
        [NameInMap("cursor")]
        [Validation(Required=false)]
        public string Cursor { get; set; }

        /// <summary>
        /// <b>Example:</b>
        /// <para>1</para>
        /// </summary>
        [NameInMap("pageSize")]
        [Validation(Required=false)]
        public long? PageSize { get; set; }

        /// <summary>
        /// <para>This parameter is required.</para>
        /// 
        /// <b>Example:</b>
        /// <para>record0001</para>
        /// </summary>
        [NameInMap("recordId")]
        [Validation(Required=false)]
        public string RecordId { get; set; }

    }

}
