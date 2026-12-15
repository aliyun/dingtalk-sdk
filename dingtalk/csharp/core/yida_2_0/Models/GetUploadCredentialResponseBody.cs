// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkyida_2_0.Models
{
    public class GetUploadCredentialResponseBody : TeaModel {
        [NameInMap("result")]
        [Validation(Required=false)]
        public GetUploadCredentialResponseBodyResult Result { get; set; }
        public class GetUploadCredentialResponseBodyResult : TeaModel {
            /// <summary>
            /// <b>Example:</b>
            /// <para>LTAI5tXXXXXXXXXXXXXX</para>
            /// </summary>
            [NameInMap("accessid")]
            [Validation(Required=false)]
            public string Accessid { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>APP_HXXXXXXXXXXXXX</para>
            /// </summary>
            [NameInMap("appType")]
            [Validation(Required=false)]
            public string AppType { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>1763870000</para>
            /// </summary>
            [NameInMap("expire")]
            [Validation(Required=false)]
            public string Expire { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>合同附件.pdf</para>
            /// </summary>
            [NameInMap("fileName")]
            [Validation(Required=false)]
            public string FileName { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>n</para>
            /// </summary>
            [NameInMap("headerEnabled")]
            [Validation(Required=false)]
            public string HeaderEnabled { get; set; }

            [NameInMap("headers")]
            [Validation(Required=false)]
            public Dictionary<string, object> Headers { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para><a href="https://dingding-yida-demo.oss-cn-zhangjiakou.aliyuncs.com">https://dingding-yida-demo.oss-cn-zhangjiakou.aliyuncs.com</a></para>
            /// </summary>
            [NameInMap("host")]
            [Validation(Required=false)]
            public string Host { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>APP_HXXXXXXXXXXXXX_3f2a9c1e7b4d4e8f9a0b1c2d3e4f5a6b.pdf</para>
            /// </summary>
            [NameInMap("objectName")]
            [Validation(Required=false)]
            public string ObjectName { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>ALIYUN</para>
            /// </summary>
            [NameInMap("ossType")]
            [Validation(Required=false)]
            public string OssType { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>eyJleHBpcmF0aW9uIjoiMjAyNi0xMS0yM1QxMjozMDowMC4wMDBaIi...</para>
            /// </summary>
            [NameInMap("policy")]
            [Validation(Required=false)]
            public string Policy { get; set; }

            [NameInMap("privateNetwork")]
            [Validation(Required=false)]
            public bool? PrivateNetwork { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>Xk9vQ2xXXXXXXXXXXXXXXXXXXXX=</para>
            /// </summary>
            [NameInMap("signature")]
            [Validation(Required=false)]
            public string Signature { get; set; }

            /// <summary>
            /// <b>Example:</b>
            /// <para>eyJhcHBUeXBlIjoiQVBQX1BCS1QwTUZCRUJURE84VDdTTFZQIi4uLn0.c2lnbmF0dXJl</para>
            /// </summary>
            [NameInMap("uploadToken")]
            [Validation(Required=false)]
            public string UploadToken { get; set; }

        }

        [NameInMap("success")]
        [Validation(Required=false)]
        public bool? Success { get; set; }

    }

}
