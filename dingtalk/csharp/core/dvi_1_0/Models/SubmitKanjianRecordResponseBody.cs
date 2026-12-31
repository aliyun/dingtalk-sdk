// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkdvi_1_0.Models
{
    public class SubmitKanjianRecordResponseBody : TeaModel {
        [NameInMap("result")]
        [Validation(Required=false)]
        public SubmitKanjianRecordResponseBodyResult Result { get; set; }
        public class SubmitKanjianRecordResponseBodyResult : TeaModel {
            /// <summary>
            /// <b>Example:</b>
            /// <para>clip-001</para>
            /// </summary>
            [NameInMap("bizId")]
            [Validation(Required=false)]
            public string BizId { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>exec0002</para>
            /// </summary>
            [NameInMap("executionId")]
            [Validation(Required=false)]
            public string ExecutionId { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>URL_EXPIRED</para>
            /// </summary>
            [NameInMap("reason")]
            [Validation(Required=false)]
            public string Reason { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>record0001</para>
            /// </summary>
            [NameInMap("recordId")]
            [Validation(Required=false)]
            public string RecordId { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>uploading</para>
            /// </summary>
            [NameInMap("status")]
            [Validation(Required=false)]
            public string Status { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>2</para>
            /// </summary>
            [NameInMap("versionNo")]
            [Validation(Required=false)]
            public string VersionNo { get; set; }

        }

    }

}
