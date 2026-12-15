// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class GetAudioTranscriptResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public GetAudioTranscriptResponseBody body;

    public static GetAudioTranscriptResponse build(java.util.Map<String, ?> map) throws Exception {
        GetAudioTranscriptResponse self = new GetAudioTranscriptResponse();
        return TeaModel.build(map, self);
    }

    public GetAudioTranscriptResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public GetAudioTranscriptResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public GetAudioTranscriptResponse setBody(GetAudioTranscriptResponseBody body) {
        this.body = body;
        return this;
    }
    public GetAudioTranscriptResponseBody getBody() {
        return this.body;
    }

}
