// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkdvi_1_0.Models
{
    public class GetKanjianRecordResponseBody : TeaModel {
        [NameInMap("result")]
        [Validation(Required=false)]
        public GetKanjianRecordResponseBodyResult Result { get; set; }
        public class GetKanjianRecordResponseBodyResult : TeaModel {
            /// <summary>
            /// <b>Example:</b>
            /// <para>store is clean</para>
            /// </summary>
            [NameInMap("aiDescription")]
            [Validation(Required=false)]
            public string AiDescription { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>clip-001</para>
            /// </summary>
            [NameInMap("bizId")]
            [Validation(Required=false)]
            public string BizId { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>BV0000000001</para>
            /// </summary>
            [NameInMap("deviceSn")]
            [Validation(Required=false)]
            public string DeviceSn { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>600000</para>
            /// </summary>
            [NameInMap("duration")]
            [Validation(Required=false)]
            public long? Duration { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>1760000600000</para>
            /// </summary>
            [NameInMap("endTime")]
            [Validation(Required=false)]
            public long? EndTime { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>exec0001</para>
            /// </summary>
            [NameInMap("executionId")]
            [Validation(Required=false)]
            public string ExecutionId { get; set; }

            [NameInMap("fields")]
            [Validation(Required=false)]
            public List<GetKanjianRecordResponseBodyResultFields> Fields { get; set; }
            public class GetKanjianRecordResponseBodyResultFields : TeaModel {
                /// <summary>
                /// <b>Example:</b>
                /// <para>f1</para>
                /// </summary>
                [NameInMap("id")]
                [Validation(Required=false)]
                public string Id { get; set; }

                /// <summary>
                /// <b>Example:</b>
                /// <para>迎宾情况</para>
                /// </summary>
                [NameInMap("label")]
                [Validation(Required=false)]
                public string Label { get; set; }

                [NameInMap("listVisible")]
                [Validation(Required=false)]
                public bool? ListVisible { get; set; }

                /// <summary>
                /// <b>Example:</b>
                /// <para>FILLED</para>
                /// </summary>
                [NameInMap("status")]
                [Validation(Required=false)]
                public string Status { get; set; }

                /// <summary>
                /// <b>Example:</b>
                /// <para>single_select</para>
                /// </summary>
                [NameInMap("type")]
                [Validation(Required=false)]
                public string Type { get; set; }

                [NameInMap("value")]
                [Validation(Required=false)]
                public object Value { get; set; }

            }

            /// <summary>
            /// <b>Example:</b>
            /// <para>task0001</para>
            /// </summary>
            [NameInMap("mainTaskId")]
            [Validation(Required=false)]
            public string MainTaskId { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>daily-check</para>
            /// </summary>
            [NameInMap("mainTaskTitle")]
            [Validation(Required=false)]
            public string MainTaskTitle { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para><a href="https://example.com/media.mp4">https://example.com/media.mp4</a></para>
            /// </summary>
            [NameInMap("mediaUrl")]
            [Validation(Required=false)]
            public string MediaUrl { get; set; }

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
            /// <para>summarize issues</para>
            /// </summary>
            [NameInMap("reportContent")]
            [Validation(Required=false)]
            public string ReportContent { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>dingtalk_bv</para>
            /// </summary>
            [NameInMap("source")]
            [Validation(Required=false)]
            public string Source { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>1760000000000</para>
            /// </summary>
            [NameInMap("startTime")]
            [Validation(Required=false)]
            public long? StartTime { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>aiSummaried</para>
            /// </summary>
            [NameInMap("status")]
            [Validation(Required=false)]
            public string Status { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>store check passed</para>
            /// </summary>
            [NameInMap("summary")]
            [Validation(Required=false)]
            public string Summary { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para><a href="https://example.com/thumb.jpg">https://example.com/thumb.jpg</a></para>
            /// </summary>
            [NameInMap("thumbnailUrl")]
            [Validation(Required=false)]
            public string ThumbnailUrl { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>store-check</para>
            /// </summary>
            [NameInMap("title")]
            [Validation(Required=false)]
            public string Title { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>100</para>
            /// </summary>
            [NameInMap("uploadProgress")]
            [Validation(Required=false)]
            public long? UploadProgress { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>1</para>
            /// </summary>
            [NameInMap("versionNo")]
            [Validation(Required=false)]
            public long? VersionNo { get; set; }

        }

    }

}
