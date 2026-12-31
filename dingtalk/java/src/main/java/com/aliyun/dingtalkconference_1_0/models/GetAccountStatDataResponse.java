// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkconference_1_0.models;

import com.aliyun.tea.*;

public class GetAccountStatDataResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public GetAccountStatDataResponseBody body;

    public static GetAccountStatDataResponse build(java.util.Map<String, ?> map) throws Exception {
        GetAccountStatDataResponse self = new GetAccountStatDataResponse();
        return TeaModel.build(map, self);
    }

    public GetAccountStatDataResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public GetAccountStatDataResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public GetAccountStatDataResponse setBody(GetAccountStatDataResponseBody body) {
        this.body = body;
        return this;
    }
    public GetAccountStatDataResponseBody getBody() {
        return this.body;
    }

}
