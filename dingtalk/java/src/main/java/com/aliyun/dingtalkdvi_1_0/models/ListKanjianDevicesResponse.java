// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class ListKanjianDevicesResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public ListKanjianDevicesResponseBody body;

    public static ListKanjianDevicesResponse build(java.util.Map<String, ?> map) throws Exception {
        ListKanjianDevicesResponse self = new ListKanjianDevicesResponse();
        return TeaModel.build(map, self);
    }

    public ListKanjianDevicesResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public ListKanjianDevicesResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public ListKanjianDevicesResponse setBody(ListKanjianDevicesResponseBody body) {
        this.body = body;
        return this;
    }
    public ListKanjianDevicesResponseBody getBody() {
        return this.body;
    }

}
