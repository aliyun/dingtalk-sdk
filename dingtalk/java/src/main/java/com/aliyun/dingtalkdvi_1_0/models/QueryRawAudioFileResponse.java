// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class QueryRawAudioFileResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public QueryRawAudioFileResponseBody body;

    public static QueryRawAudioFileResponse build(java.util.Map<String, ?> map) throws Exception {
        QueryRawAudioFileResponse self = new QueryRawAudioFileResponse();
        return TeaModel.build(map, self);
    }

    public QueryRawAudioFileResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public QueryRawAudioFileResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public QueryRawAudioFileResponse setBody(QueryRawAudioFileResponseBody body) {
        this.body = body;
        return this;
    }
    public QueryRawAudioFileResponseBody getBody() {
        return this.body;
    }

}
