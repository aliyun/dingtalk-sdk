// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class StartKanjianRecordingResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public StartKanjianRecordingResponseBody body;

    public static StartKanjianRecordingResponse build(java.util.Map<String, ?> map) throws Exception {
        StartKanjianRecordingResponse self = new StartKanjianRecordingResponse();
        return TeaModel.build(map, self);
    }

    public StartKanjianRecordingResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public StartKanjianRecordingResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public StartKanjianRecordingResponse setBody(StartKanjianRecordingResponseBody body) {
        this.body = body;
        return this;
    }
    public StartKanjianRecordingResponseBody getBody() {
        return this.body;
    }

}
